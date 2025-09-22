from django.http import JsonResponse

from token_auth.models import Token


class authMiddleware(object):
    def process_request(self, request):
        token = request.META.get('HTTP_AUTHORIZATION')
        if token:
            try:
                token_obj = Token.objects.get(token=token)
                request.user = token_obj.user
            except Token.DoesNotExist:
                return JsonResponse({'error': 'Invalid token'}, status=401)