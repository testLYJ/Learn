from Demos.win32ts_logoff_disconnected import username
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.contrib.auth import authenticate
from .models import Token
import uuid
# Create your views here.

@require_http_methods(['POST'])
def obtain_token(request):
    username = request.POST['username']
    password = request.POST['password']
    user = authenticate(username=username, password=password)
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        if not created:
            token.token = uuid.uuid4()
            token.save()
        return JsonResponse({'token': token.token})
    else:
        return JsonResponse({'error': 'Invalid credentials'}, status=401)


from django.http import JsonResponse
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET"])
def protected_view(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    return JsonResponse({'message': 'Hello, authenticated user!'})

