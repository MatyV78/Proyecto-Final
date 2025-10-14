from django.shortcuts import render

# Create your views here.


## Pagina principal ##

def vuelos(request):
    return render(request, 'secciones/vuelos.html')

def hoteles(request):
    return render(request, 'secciones/hoteles.html')

def Apaquetes(request):
    return render(request, 'secciones/paquetes.html')



## Panel de administración ##

def panel(request):
    return render(request, 'administrador/panel.html')

def actividades(request):
    return render(request, 'administrador/actividades.html')

def alojamientos(request):
    return render(request, 'administrador/alojamientos.html')

def paquetes(request):
    return render(request, 'administrador/paquetes.html')

def admVuelos(request):
    return render(request, 'administrador/administrar/admVuelos.html')