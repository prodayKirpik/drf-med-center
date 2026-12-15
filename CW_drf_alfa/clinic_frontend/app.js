// Адрес Django API. Если сервер запущен на другом адресе/порту — поменяйте эту строку.
const API_BASE = "http://127.0.0.1:8000";

const $ = (selector) => document.querySelector(selector);
const state = { token: localStorage.getItem("clinic_token"), user: null, doctors: [] };

function authHeaders(extra = {}) {
  return { ...extra, ...(state.token ? { Authorization: `Bearer ${state.token}` } : {}) };
}
async function api(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: authHeaders({
      ...(options.body ? { "Content-Type": "application/json" } : {}),
      ...(options.headers || {})
    })
  });
  const raw = await response.text();
  let data = null;
  try { data = raw ? JSON.parse(raw) : null; } catch { data = raw; }
  if (!response.ok) {
    const message = typeof data === "string" ? data :
      data?.detail || Object.entries(data || {}).map(([k,v]) => `${k}: ${Array.isArray(v) ? v.join(", ") : v}`).join("\n") ||
      `Ошибка сервера (${response.status})`;
    throw new Error(message);
  }
  return data;
}
function listFrom(data) { return Array.isArray(data) ? data : (data?.results || []); }
function escapeHTML(value = "") {
  return String(value).replace(/[&<>"']/g, ch => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" }[ch]));
}
function showToast(message) {
  const toast = $("#toast"); toast.textContent = message; toast.classList.add("show");
  clearTimeout(showToast.timer); showToast.timer = setTimeout(() => toast.classList.remove("show"), 3200);
}
function showAuthMessage(message, isError = true) {
  const el = $("#authMessage"); el.textContent = message; el.style.color = isError ? "#b34d4d" : "var(--teal)";
}
function switchAuth(mode) {
  document.querySelectorAll(".auth-tab").forEach(b => b.classList.toggle("active", b.dataset.auth === mode));
  $("#loginForm").classList.toggle("hidden", mode !== "login");
  $("#registerForm").classList.toggle("hidden", mode !== "register");
  showAuthMessage("");
}
document.querySelectorAll("[data-auth]").forEach(b => b.addEventListener("click", () => switchAuth(b.dataset.auth)));

$("#loginForm").addEventListener("submit", async e => {
  e.preventDefault(); showAuthMessage("Выполняется вход…", false);
  const form = new FormData(e.currentTarget);
  try {
    // Ваш LoginAPIView возвращает именно поле "token", не "access".
    const result = await api("/api/user/login/", { method:"POST", body:JSON.stringify(Object.fromEntries(form)) });
    if (!result.token) throw new Error("Сервер не вернул token. Проверьте LoginAPIView.");
    state.token = result.token; localStorage.setItem("clinic_token", state.token);
    await enterApp();
  } catch (err) { showAuthMessage(err.message); }
});
$("#registerForm").addEventListener("submit", async e => {
  e.preventDefault(); showAuthMessage("Создаём аккаунт…", false);
  const form = new FormData(e.currentTarget);
  try {
    await api("/api/user/register/", { method:"POST", body:JSON.stringify(Object.fromEntries(form)) });
    showAuthMessage("Аккаунт создан. Теперь войдите.", false);
    e.currentTarget.reset(); switchAuth("login");
  } catch (err) { showAuthMessage(err.message); }
});
$("#openAuthBtn").addEventListener("click", () => { $("#authView").classList.remove("hidden"); $("#appView").classList.add("hidden"); });
$("#logoutBtn").addEventListener("click", logout);
function logout() {
  state.token = null; state.user = null; localStorage.removeItem("clinic_token");
  $("#authView").classList.remove("hidden"); $("#appView").classList.add("hidden");
  $("#mainNav").classList.add("hidden"); $("#logoutBtn").classList.add("hidden");
  $("#openAuthBtn").classList.remove("hidden"); $("#userLabel").textContent = "";
  showToast("Вы вышли из аккаунта.");
}

async function enterApp() {
  try {
    state.user = await api("/api/user/profile/");
    $("#authView").classList.add("hidden"); $("#appView").classList.remove("hidden");
    $("#mainNav").classList.remove("hidden"); $("#logoutBtn").classList.remove("hidden");
    $("#openAuthBtn").classList.add("hidden");
    $("#userLabel").textContent = state.user.username;
    $("#welcomeName").textContent = state.user.username;
    navigate("home");
    await Promise.allSettled([loadDoctors(), loadInformation()]);
    await loadAppointments();
  } catch (err) {
    logout(); showToast(`Не удалось загрузить профиль: ${err.message}`);
  }
}

function navigate(section) {
  document.querySelectorAll(".page-section").forEach(s => s.classList.add("hidden"));
  $(`#${section}Section`)?.classList.remove("hidden");
  document.querySelectorAll(".nav-link").forEach(b => b.classList.toggle("active", b.dataset.section === section));
  if (section === "appointments") loadAppointments();
  if (section === "doctors") loadDoctors();
  if (section === "information") loadInformation();
}
document.querySelectorAll("[data-section]").forEach(b => b.addEventListener("click", () => navigate(b.dataset.section)));
document.querySelectorAll("[data-go]").forEach(b => b.addEventListener("click", () => navigate(b.dataset.go)));

async function loadDoctors() {
  const container = $("#doctorsGrid");
  container.innerHTML = '<div class="empty-state">Загружаем список врачей…</div>';
  try {
    // В вашем doctors/urls.py маршрут называется "doctors" (без завершающего слеша).
    const data = await api("/api/doctors/doctors");
    state.doctors = listFrom(data);
    container.innerHTML = state.doctors.length ? state.doctors.map(doc => `
      <article class="doctor-card">
        <div class="doctor-avatar">${escapeHTML((doc.name || "В").slice(0,1).toUpperCase())}</div>
        <h3>${escapeHTML(doc.name)}</h3>
        <p>Специалист клиники</p>
        <button class="button button-primary" data-book="${Number(doc.id)}" data-name="${escapeHTML(doc.name)}">Записаться</button>
      </article>`).join("") : '<div class="empty-state">Пока нет добавленных врачей.</div>';
    container.querySelectorAll("[data-book]").forEach(btn => btn.addEventListener("click", () => openBooking(btn.dataset.book, btn.dataset.name)));
  } catch (err) { container.innerHTML = `<div class="empty-state">Не удалось загрузить врачей: ${escapeHTML(err.message)}</div>`; }
}

function openBooking(doctorId, doctorName) {
  $("#bookingForm").elements.doctor.value = doctorId;
  $("#bookingDoctorName").textContent = doctorName;
  const min = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0,16);
  $("#bookingForm").elements.date.min = min;
  $("#bookingMessage").textContent = "";
  $("#bookingDialog").showModal();
}
$("#closeBooking").addEventListener("click", () => $("#bookingDialog").close());
$("#bookingForm").addEventListener("submit", async e => {
  e.preventDefault();
  const doctor = Number(e.currentTarget.elements.doctor.value);
  const localDate = e.currentTarget.elements.date.value;
  if (!localDate) return;
  try {
    await api("/api/appointments/create/", {
      method:"POST",
      body:JSON.stringify({ doctor, date:new Date(localDate).toISOString() })
    });
    $("#bookingDialog").close(); e.currentTarget.reset();
    showToast("Вы успешно записались на приём.");
    await loadAppointments();
  } catch (err) { $("#bookingMessage").textContent = err.message; }
});

async function loadAppointments() {
  const container = $("#appointmentsList");
  if (!container) return;
  container.innerHTML = '<div class="empty-state">Загружаем ваши записи…</div>';
  try {
    // Для этого списка добавьте endpoint /api/appointments/my/ (код приведён в README).
    const data = await api("/api/appointments/my/");
    const rows = listFrom(data);
    container.innerHTML = rows.length ? rows.map(item => {
      const doctorName = typeof item.doctor === "object" ? item.doctor.name : `Врач №${item.doctor}`;
      const date = new Date(item.date).toLocaleString("ru-RU", { dateStyle:"medium", timeStyle:"short" });
      return `<article class="appointment-card">
        <div><h3>${escapeHTML(doctorName)}</h3><p>${escapeHTML(date)}</p></div>
        <button class="button button-outline" data-delete="${Number(item.id)}">Отменить запись</button>
      </article>`;
    }).join("") : '<div class="empty-state">У вас пока нет записей на приём.</div>';
    container.querySelectorAll("[data-delete]").forEach(btn => btn.addEventListener("click", () => deleteAppointment(btn.dataset.delete)));
  } catch (err) {
    container.innerHTML = `<div class="empty-state">Не удалось загрузить записи: ${escapeHTML(err.message)}<br><br>Проверьте, что добавили endpoint <b>/api/appointments/my/</b> из README.</div>`;
  }
}
async function deleteAppointment(id) {
  if (!confirm("Вы действительно хотите отменить эту запись?")) return;
  try {
    await api(`/api/appointments/delete/${id}/`, { method:"DELETE" });
    showToast("Запись отменена."); await loadAppointments();
  } catch (err) { showToast(`Не удалось отменить запись: ${err.message}`); }
}

async function loadInformation() {
  const container = $("#informationList");
  container.innerHTML = '<div class="empty-state">Загружаем новости…</div>';
  try {
    const data = await api("/api/information/view/");
    const rows = listFrom(data);
    container.innerHTML = rows.length ? rows.map(item => `
      <article class="news-card">
        <div class="news-date">${escapeHTML(item.date || "")}</div>
        <h3>${escapeHTML(item.title)}</h3>
        <p>${escapeHTML(item.content)}</p>
      </article>`).join("") : '<div class="empty-state">Пока нет новостей.</div>';
  } catch (err) { container.innerHTML = `<div class="empty-state">Не удалось загрузить новости: ${escapeHTML(err.message)}</div>`; }
}

if (state.token) enterApp();
