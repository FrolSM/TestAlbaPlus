import json
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.shortcuts import render
from django.http import JsonResponse
from .models import Material

def material_accept_page(request):
    """
    Отображает страницу приема материала.
    Пока без логики — только интерфейс.
    """
    return render(request, 'warehouse/accept.html')


def search_material(request):
    """
    API: поиск материала по штрих-коду.
    """

    barcode = request.GET.get("barcode") # берём barcode из URL (?barcode=123)

    if not barcode:
        return JsonResponse({
            "found": False,
            "error": "empty barcode"
        })

    try:
        material = Material.objects.get(barcode=barcode)

        return JsonResponse({
            "found": True, #статус нахождения
            "name": material.name,
            "width": material.width,
            "weight": material.weight,
            "accepted": material.is_accepted,
        })

    except Material.DoesNotExist:
        return JsonResponse({
            "found": False
        })


@csrf_exempt
@require_POST
def accept_material(request):
    """
    API: принять материал на склад.

    Логика:
    - проверка входных данных
    - поиск материала по штрих-коду
    - защита от повторной приемки
    - сохранение статуса
    """

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({
            "status": "error",
            "message": "invalid json"
        }, status=400)

    barcode = data.get("barcode")
    name = data.get("name")
    width = data.get("width")
    weight = data.get("weight")

    # 🔴 Валидация обязательных полей
    if not all([barcode, name, width, weight]):
        return JsonResponse({
            "status": "error",
            "message": "missing fields"
        }, status=400)

    material, created = Material.objects.get_or_create(
        barcode=barcode,
        defaults={
            "name": name,
            "width": width,
            "weight": weight,
            "is_accepted": False
        }
    )

    # ⚠ уже принят
    if material.is_accepted:
        return JsonResponse({
            "status": "already accepted"
        })

    material.name = name
    material.width = width
    material.weight = weight
    material.is_accepted = True
    material.save()

    return JsonResponse({
        "status": "accepted",
        "created": created
    })
