from django.shortcuts import render

def home(request):
    contexto = {
    'saludo': '¡Mi primer template funciona!',
    'usuario': 'Fabian Torres',
    'edad': 16,
    'activo': True,
    'lista_items': ['Rojo', 'Verde', 'Gris'],
    'configuracion': {
    'tema': 'oscuro',
    'idioma': 'es'
    }
    }
    return render(request, 'home.html', contexto)