from django.shortcuts import render, get_object_or_404, redirect
from django import forms
from django.http import HttpResponse
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Specialty, Doctor, Patient
from AppointmentApp.models import Appointment
from django.contrib.auth.views import LoginView, LogoutView

def home(request, name):
    return render(request, 'home.html', {'name': name})

# ---------- LIST VIEW ----------
class SpecialtyListView(ListView):
    model = Specialty
    template_name = 'liste.html'
    context_object_name = 'specialities'
    ordering = ['name']

# ---------- DETAIL ----------
def detailSpeciality(request, id):
    try:
        speciality = Specialty.objects.get(pk=id)
        liste_doc = speciality.doctors.all()
    except Specialty.DoesNotExist:
        return render(request, 'detail.html', {
            'error': 'Specialité introuvable'
        })

    return render(request, 'detail.html', {
        'speciality': speciality,
        'liste_doc': liste_doc,
    })

# ---------- ADD VIEW ----------
class SpecialtyForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ['name']

class SpecialtyCreateView(CreateView):
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'form.html'
    success_url = reverse_lazy('specialities')

# ================= TD - PARTIE IV & V =================

# --- IV.1 bonjour ---
def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")

# --- V.8 ListMedecin ListView ---
class ListMedecinView(ListView):
    model = Doctor
    template_name = 'ListMedecin.html'
    context_object_name = 'medecins'
    ordering = ['username']

# --- IV.3 DetailMedecin ---
def DetailMedecin(request, id):
    medecin = get_object_or_404(Doctor, pk=id)
    rdvs = Appointment.objects.filter(doctor=medecin)
    return render(request, 'DetailMedecin.html', {'medecin': medecin, 'rdvs': rdvs})

# --- V.9 ListPatient ---
class ListPatientView(ListView):
    model = Patient
    template_name = 'ListPatient.html'
    context_object_name = 'patients'
    ordering = ['username']

# --- V.9.2 MesRdv ---
def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    rdvs = Appointment.objects.filter(patient=patient).order_by('appointment_date')
    return render(request, 'MesRdv.html', {'patient': patient, 'rdvs': rdvs})

# --- V.10 UpdateRdv - ken En attente ---
class UpdateRdvView(UpdateView):
    model = Appointment
    fields = ['appointment_date', 'reason']
    template_name = 'UpdateRdv.html'

    def get_queryset(self):
        return Appointment.objects.filter(status=Appointment.Status.PENDING)

    def get_success_url(self):
        return reverse_lazy('MesRdv', kwargs={'patient_id': self.object.patient.pk})

# --- V.11 Annuler ---
def AnnulerRdv(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        rdv.status = Appointment.Status.CANCELLED
        rdv.save()
        return redirect('MesRdv', patient_id=rdv.patient.pk)
    return redirect('MesRdv', patient_id=rdv.patient.pk)

# --- V.12 DeleteRdv ---
class DeleteRdvView(DeleteView):
    model = Appointment
    template_name = 'DeleteRdv.html'

    def get_success_url(self):
        return reverse_lazy('ListPatient')
class loginView(LoginView):
    template_name = 'login.html'