from django.urls import path
from .views import home, AppointmentListView, appointment_create, doctor_list

urlpatterns = [
    path('', home, name='home'),
    path('appointments/', AppointmentListView.as_view(), name='appointment-list'),
    path('appointments/new/', appointment_create, name='appointment-create'),
    path('doctors/', doctor_list, name='doctor-list'),
]