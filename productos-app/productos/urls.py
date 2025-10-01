from django.urls import path
from inventario import views

urlpatterns = [
    path('', views.listar_productos, name='listar'),
    path('registrar/', views.registrar_producto, name='registrar'),
]
