from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from google import genai
from django.conf import settings 
from doctors.models import Doctor
from patients.models import Patient 
# Create your views here.
@login_required
def dashboard_home(request):
    return render(request, 'dashboard_home.html')


@login_required
def dashboard_ai_hospital(request):
    if request.method == 'POST':
        user_query = request.POST.get('query')
        client = genai.Client(api_key=settings.GEMINI_API_KEY )
        doctors = Doctor.objects.all()
        patients = Patient.objects.all()

        doctors = list(doctors.values())
        patients = list(patients.values())

        final_query = f"""
You are an AI assistant for a MOJO hospital system.

PATIENT DATA:
{patients}

DOCTOR DATA:
{doctors}

RULES:
- Find patient ONLY from PATIENT DATA
- Match names exactly
- If found, return full patient record in very good way written
- If not found, say "Not found"

QUESTION:
{user_query}
"""
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=final_query,
        )

        answer = response.text 
        

        return render(request, 'dashboard_ai_hospital.html', {
            'answer':  answer
        })
    return render(request, 'dashboard_ai_hospital.html', )



# AIzaSyBBTeNDwzCs31qMA6UIvs8O2OfAwOIRC8c 


# projects/1024162353284
# 1024162353284


  
