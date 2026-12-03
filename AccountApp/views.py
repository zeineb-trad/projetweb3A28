from django.shortcuts import render
from django import forms
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Specialty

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