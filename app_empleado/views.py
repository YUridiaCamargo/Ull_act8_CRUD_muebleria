from django.shortcuts import render, redirect
from .models import Empleado

# Listar empleados
def listar_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'listar_empleados.html', {'empleados': empleados})

# Agregar empleado
def agregar_empleado(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        edad = request.POST['edad']
        cargo = request.POST['cargo']
        telefono = request.POST['telefono']
        sueldo = request.POST['sueldo']

        Empleado.objects.create(
            nombre=nombre,
            edad=edad,
            cargo=cargo,
            telefono=telefono,
            sueldo=sueldo
        )
        return redirect('listar_empleados')
    return render(request, 'agregar_empleado.html')

# Editar empleado
def editar_empleado(request, id_empleado):
    empleado = Empleado.objects.get(id_empleado=id_empleado)
    if request.method == 'POST':
        empleado.nombre = request.POST['nombre']
        empleado.edad = request.POST['edad']
        empleado.cargo = request.POST['cargo']
        empleado.telefono = request.POST['telefono']
        empleado.sueldo = request.POST['sueldo']
        empleado.save()
        return redirect('listar_empleados')
    return render(request, 'editar_empleado.html', {'empleado': empleado})

# Borrar empleado
def borrar_empleado(request, id_empleado):
    empleado = Empleado.objects.get(id_empleado=id_empleado)
    empleado.delete()
    return redirect('listar_empleados')
