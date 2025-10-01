from django.shortcuts import render, redirect
from .models import Producto

def listar_productos(request):
    productos = Producto.objects.all()
    return render(request, 'inventario/listar.html', {'productos': productos})

def registrar_producto(request):
    if request.method == 'POST':
        Producto.objects.create(
            nombre=request.POST['nombre'],
            descripcion=request.POST['descripcion'],
            precio=request.POST['precio'],
            stock=request.POST['stock'],
            categoria=request.POST['categoria']
        )
        return redirect('listar')
    return render(request, 'inventario/registrar.html')
