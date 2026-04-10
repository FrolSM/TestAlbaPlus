from django.urls import path
from . import views

urlpatterns = [
    path('accept/', views.material_accept_page, name='material_accept'),
    path('api/search/', views.search_material, name='search_material'),
    path('api/accept/', views.accept_material, name='accept_material'),
]
