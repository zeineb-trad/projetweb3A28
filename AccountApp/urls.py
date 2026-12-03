from django.urls import path
from .views import home, SpecialtyListView, detailSpeciality, SpecialtyCreateView

urlpatterns = [
    path('home/<str:name>/', home, name="homePage"),
    path('specialities/', SpecialtyListView.as_view(), name="specialities"),
    path('specialities/new/', SpecialtyCreateView.as_view(), name="speciality-create"),
    path('specialities/<int:id>/', detailSpeciality, name="detailSpeciality"),
]