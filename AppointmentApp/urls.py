from django.urls import path, include, re_path
from rest_framework.routers import DefaultRouter
from .views import home, AppointmentListView, appointment_create, doctor_list, AppointmentViewSet
from .views import ListeRdvParStatut, DetailRdv, RdvListView, RdvDetailView, PrendreRdvView

router = DefaultRouter()
router.register(r'api/appointments', AppointmentViewSet, basename='appointment-api')

urlpatterns = [
    # El 9dim mte3ek
    path('', home, name='home'),
    path('appointments/', AppointmentListView.as_view(), name='appointments'),
    path('appointments/new/', appointment_create, name='appointment-create'),
    path('doctors/', doctor_list, name='doctor-list'),
    path('', include(router.urls)),

    # TD
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", ListeRdvParStatut, name='ListeRdvParStatut'),
    path('rdv/<int:patient_id>/<int:rdv_id>/', DetailRdv, name='DetailRdv'),
    path('rdv/', RdvListView.as_view(), name='RdvList'),
    path('rdv/detail/<int:pk>/', RdvDetailView.as_view(), name='RdvDetail'),
    path('rdv/<int:patient_id>/nouveau/', PrendreRdvView.as_view(), name='PrendreRdv'),
]