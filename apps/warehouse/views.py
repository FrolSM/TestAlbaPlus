from django.shortcuts import render


def material_accept_page(request):
    """
    Отображает страницу приема материала.
    Пока без логики — только интерфейс.
    """
    return render(request, 'warehouse/accept.html')
