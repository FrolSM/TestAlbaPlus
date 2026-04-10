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

    Логика:
    - если найден → возвращаем данные
    - если нет → возвращаем found=False
    - если уже принят → флаг accepted=True
    """

    barcode = request.GET.get("barcode")

    if not barcode:
        return JsonResponse({
            "found": False,
            "error": "empty barcode"
        })

    try:
        material = Material.objects.get(barcode=barcode)

        return JsonResponse({
            "found": True,
            "name": material.name,
            "width": material.width,
            "weight": material.weight,
            "accepted": material.is_accepted,
        })

    except Material.DoesNotExist:
        return JsonResponse({
            "found": False
        })
