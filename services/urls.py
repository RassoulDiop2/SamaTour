from django.urls import path
from django.http import JsonResponse

def health(request):
    return JsonResponse({'status': 'ok', 'app': 'services'})

urlpatterns = [
    path('health/', health, name='services-health'),
]
