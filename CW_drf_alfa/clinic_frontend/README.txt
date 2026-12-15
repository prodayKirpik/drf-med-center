FRONTEND ДЛЯ control_work_drf_alfa
=================================

Файлы:
- index.html
- style.css
- app.js

ЗАПУСК
1. Запустите Django:
   python manage.py runserver
2. Откройте папку clinic_frontend в VS Code.
3. Запустите index.html через расширение Live Server.
   Ожидаемый адрес: http://127.0.0.1:5500
4. Если Django работает не на http://127.0.0.1:8000, измените API_BASE в app.js.

ВАЖНО: ДОБАВИТЬ СПИСОК СОБСТВЕННЫХ ЗАПИСЕЙ
Текущий backend в архиве не содержит отдельного endpoint, который возвращает записи
только текущего пользователя. Frontend обращается к /api/appointments/my/.
Добавьте в appointments/views.py:

class AppointmentsMyAPIView(generics.ListAPIView):
    serializer_class = AppointmentsSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Appointments.objects.filter(user=self.request.user).select_related('doctor')

Затем в appointments/urls.py импортируйте AppointmentsMyAPIView и добавьте маршрут
ДО маршрута delete:

path('my/', AppointmentsMyAPIView.as_view()),

Например, импорт можно расширить так:
from appointments.views import (
    AppointmentsListAPIView,
    AppointmentsCreateAPIView,
    AppointmentsDeleteAPIView,
    AppointmentsBusyAPIView,
    AppointmentsMyAPIView,
)

И urlpatterns:
path('my/', AppointmentsMyAPIView.as_view()),

ПРОВЕРКИ
- В settings.py уже настроен CORS для http://127.0.0.1:5500 и http://localhost:5500.
- LoginAPIView возвращает {"token": "..."} — frontend использует именно это поле.
- Создание записи отправляет doctor (ID врача) и date (дата/время в ISO формате).
- Удаление отправляет DELETE /api/appointments/delete/<id>/.
- Маршрут списка врачей в проекте — /api/doctors/doctors (без завершающего слеша).
- Регистрация в текущем serializer принимает username, email, password.
- Backend в архиве возвращает пагинированные ответы для списков; frontend умеет читать поле results.

ПРИМЕЧАНИЯ ПО BACKEND
1. AppointmentsBusyAPIView в архиве отдаёт все записи, доступные через этот endpoint, а не только записи
   текущего пользователя. Не используйте этот endpoint как список "Мои записи". Для приватного списка
   используется новый /my/.
2. В модели User поле role не назначает автоматически is_staff. DRF IsAdminUser проверяет is_staff.
3. Не публикуйте .env, SECRET_KEY или данные базы данных. В архив frontend эти файлы не включены.
