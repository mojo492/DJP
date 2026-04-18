from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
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