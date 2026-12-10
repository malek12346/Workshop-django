from django.shortcuts import render
from django.http import HttpResponse

from .models import Doctor
# Create your views here.
def hello(request,name):
    return HttpResponse(f"hello {(name)}")


def doctor_list(request):
    doctors = Doctor.objects.prefetch_related('specialties').order_by('last_name', 'first_name')
    return render(request, 'AccountApp/doctor_list.html', {'doctors': doctors})
