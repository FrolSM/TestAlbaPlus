from django.urls import path
from . import views

urlpatterns = [
    path('accept/', views.material_accept_page, name='material_accept'),
]