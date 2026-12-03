from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import home, AppointmentListView, appointment_create, doctor_list, AppointmentViewSet

router = DefaultRouter()
router.register(r'api/appointments', AppointmentViewSet, basename='appointment-api')

urlpatterns = [
    path('', home, name='home'),
    path('appointments/', AppointmentListView.as_view(), name='appointments'),
    path('appointments/new/', appointment_create, name='appointment-create'),
    path('doctors/', doctor_list, name='doctor-list'),
    path('', include(router.urls)),
]