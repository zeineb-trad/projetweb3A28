from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from rest_framework import viewsets
from AccountApp.models import Doctor, Patient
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
            return redirect('appointments')
    else:
        form = AppointmentForm()
    return render(request, 'appointment_form.html', {'form': form})

def doctor_list(request):
    return render(request, 'doctor_list.html', {'doctors': Doctor.objects.all()})

# ================= TD - PARTIE IV & V =================

# --- IV.5 Liste RDV par statut ---
def ListeRdvParStatut(request, status):
    mapping = {'en-attente': 'PENDING', 'confirme': 'CONFIRMED', 'annule': 'CANCELLED'}
    db_status = mapping.get(status)
    rdvs = Appointment.objects.filter(status=db_status)
    return render(request, 'ListeRdv.html', {'rdvs': rdvs, 'status': status})

# --- IV.7 DetailRdv ---
def DetailRdv(request, patient_id, rdv_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient=patient)
    return render(request, 'DetailRdv.html', {'rdv': rdv, 'patient': patient})

# --- V.13 ListView RDV ---
class RdvListView(ListView):
    model = Appointment
    template_name = 'ListeRdv.html'
    context_object_name = 'rdvs'
    ordering = ['appointment_date']

# --- V.14 DetailView RDV ---
class RdvDetailView(DetailView):
    model = Appointment
    template_name = 'DetailRdv.html'
    context_object_name = 'rdv'

# --- V.15 PrendreRdv ---
class PrendreRdvView(CreateView):
    model = Appointment
    fields = ['doctor', 'appointment_date', 'reason']
    template_name = 'PrendreRdv.html'

    def form_valid(self, form):
        form.instance.patient = get_object_or_404(Patient, pk=self.kwargs['patient_id'])
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('MesRdv', kwargs={'patient_id': self.kwargs['patient_id']})