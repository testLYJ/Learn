from Demos.win32ts_logoff_disconnected import username
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.contrib.auth import authenticate
import uuid
# Create your views here.


from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import login


def user_register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
        return redirect('login_web')
    else:
        return render(request, 'register.html')

def login_web(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')


        return redirect('home')
    else:
        return render(request, 'login_web.html')