from django.shortcuts import render, redirect
from django.views.generic import ListView
from rest_framework import viewsets
from AccountApp.models import Doctor
from .models import Appointment
from .serializers import AppointmentSerializer
from .forms import AppointmentForm

# --- API ---
class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all().order_by('appointment_date')
    serializer_class = AppointmentSerializer

# --- Front-Office ---
def home(request):
    return render(request, 'home.html', {'doctors': Doctor.objects.all()})

class AppointmentListView(ListView):
    model = Appointment
    template_name = 'appointment_list.html'
    context_object_name = 'appointments'

def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('appointment-list')
    else:
        form = AppointmentForm()
    return render(request, 'appointment_form.html', {'form': form})

def doctor_list(request):
    return render(request, 'doctor_list.html', {'doctors': Doctor.objects.all()})