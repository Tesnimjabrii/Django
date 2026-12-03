
from django.shortcuts import render
from django.http import HttpResponse, Http404
from django.urls import reverse_lazy
from AccountApp.models import Specialty
from django.views.generic import ListView,CreateView
# Create your views here.

def home(req, name):
    return HttpResponse(f"Hello {name} !!!")


#def listSpecialities(request):
#    specialities = Specialty.objects.all()
 #   return render(request, "accounts/liste.html", {
  #      "specialities": specialities
   # })

class ListSpecialitiesView(ListView):
    model = Specialty
    template_name = "accounts/liste.html"
    context_object_name = "specialities"

class AddSpecialityView(CreateView):
    model=Specialty
    template_name="accounts/form.html"
    fields='__all__'
    success_url = reverse_lazy('listeSpecialities')


def detailSpecialities(req, id):
    try:
        speciality = Specialty.objects.get(pk=id)
        liste_doc = speciality.doctors.all()

    except Specialty.DoesNotExist:
        raise Http404("The doctor does not exist!")

    return render(req, "accounts/detail_specialty.html", {
        "spec": speciality,
        "doctors": liste_doc
    })
