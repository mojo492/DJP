from urllib import request
from django.shortcuts import render, redirect, get_object_or_404 ,redirect 
from django.contrib.auth.decorators import login_required

from patients.models import Patient
from .models import Doctor

@login_required(login_url='/login')
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors_list.html', {'Doctors': doctors})

@login_required
def doctor_delete(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    doctor.delete()
    return redirect('/doctors')
 
@login_required
def doctor_edit(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    if request.method == 'POST':
        doctor.name = request.POST.get('name')
        doctor.specialization = request.POST.get('specialization')
        doctor.email = request.POST.get('email')
        doctor.phone = request.POST.get('phone')
        doctor.save()
        return redirect('/doctors')
    return render(request, 'doctor_edit.html', {'doctor': doctor})

@login_required
def doctor_edit (request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor.name = request.POST.get('name')
        doctor.specialization = request.POST.get('specialization')
        doctor.save()
        return redirect('/doctors')

    return render(request, 'doctor_edit.html', {'doctor': doctor})

@login_required
def doctor_create (request):
   if request.method == 'POST':
       Doctor.objects.create(
           name = request.POST.get('name'),
           specialization = request.POST.get('specialization')
       )
       return redirect('/doctors')
   
   return render(request, 'doctor_create.html')

@login_required
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    doctor.delete()
    return redirect('/doctors')