from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout 
import resend
from django.conf import settings 

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.create_user(
            username=username,
            password=password
        )
        resend.api_key = settings.RESEND_API_KEY
        resend.Emails.send(
            {
                'from': 'Mojo-Hospital <onboarding@resend.dev>',
                'to': 'muhammadabdulhamid492@gmail.com',
                'subject': 'Hello, Thanks for Signing up.',
                'text': 'Your account has been created.',
                'html': f'<h1> Welcome {user.username}</h1><p>Your account has been created successfully.</p>'
            }
        )
        auth_login(request, user)
        return redirect('/dashboard/')
    else:
        return render(request, 'user_signup.html')

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'user_login.html', {'error': 'Invalid credentials'})
    else:
        return render(request, 'user_login.html')

def logout(request):
    auth_logout(request)
    return redirect('/login/')