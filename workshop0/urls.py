from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from AccountApp.views import DoctorViewSet, PatientViewSet, SpecialtyViewSet
from AppointmentApp.views import AppointmentViewSet

router = DefaultRouter()
router.register(r'doctors', DoctorViewSet)
router.register(r'patients', PatientViewSet)
router.register(r'specialties', SpecialtyViewSet)
router.register(r'appointments', AppointmentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', include('AppointmentApp.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)