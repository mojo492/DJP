from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Appointment

@login_required
def appointments_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointments_list.html', {'appointments': appointments})