from django.urls import path
from .views import home, SpecialtyListView, detailSpeciality, SpecialtyCreateView
from .views import bonjour, ListMedecinView, DetailMedecin, ListPatientView, MesRdv, UpdateRdvView, AnnulerRdv, DeleteRdvView
from django.urls import path
from .views import *
from django.contrib.auth.views import LogoutView

urlpatterns = [
    # El 9dim mte3ek
    path('home/<str:name>/', home, name="homePage"),
    path('specialities/', SpecialtyListView.as_view(), name="specialities"),
    path('specialities/new/', SpecialtyCreateView.as_view(), name="speciality-create"),
    path('specialities/<int:id>/', detailSpeciality, name="detailSpeciality"),
    # El TD jdid
    path('bonjour/<str:classe>/', bonjour, name='bonjour'),
    path('medecins/', ListMedecinView.as_view(), name='ListMedecin'),
    path('medecins/<int:id>/', DetailMedecin, name='DetailMedecin'),
    path('patients/', ListPatientView.as_view(), name='ListPatient'),
    path('patients/<int:patient_id>/rdv/', MesRdv, name='MesRdv'),
    path('rdv/<int:pk>/update/', UpdateRdvView.as_view(), name='UpdateRdv'),
    path('rdv/<int:pk>/annuler/', AnnulerRdv, name='AnnulerRdv'),
    path('rdv/<int:pk>/supprimer/', DeleteRdvView.as_view(), name='DeleteRdv'),
    path('login/', loginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]