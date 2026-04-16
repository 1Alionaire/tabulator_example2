import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Client


def clients_page(request):
    """Страница с таблицей клиентов"""
    return render(request, 'main/index.html')


def clients_api(request):
    """GET: Получить всех клиентов"""
    clients = Client.objects.all().values(
        'id', 'name', 'email', 'phone', 'company', 'status', 'is_active', 'rating'
    )
    return JsonResponse(list(clients), safe=False)


@csrf_exempt
@require_http_methods(["POST"])
def client_add(request):
    """POST: Добавить клиента"""
    try:
        data = json.loads(request.body)
        client = Client.objects.create(
            name=data.get('name', ''),
            email=data.get('email', ''),
            phone=data.get('phone', ''),
            company=data.get('company', ''),
            status=data.get('status', 'Новый'),
            is_active=data.get('is_active', True),
            rating=data.get('rating', 0),
        )
        return JsonResponse({
            'status': 'ok',
            'id': client.id
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["POST"])
def client_update(request, pk):
    """POST: Обновить клиента"""
    try:
        data = json.loads(request.body)
        client = Client.objects.get(pk=pk)
        
        for field in ['name', 'email', 'phone', 'company', 'status', 'is_active', 'rating']:
            if field in data:
                setattr(client, field, data[field])
        
        client.save()
        return JsonResponse({'status': 'ok'})
    except Client.DoesNotExist:
        return JsonResponse({'error': 'Not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["DELETE"])
def client_delete(request, pk):
    """DELETE: Удалить клиента"""
    try:
        Client.objects.filter(pk=pk).delete()
        return JsonResponse({'status': 'ok'})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
