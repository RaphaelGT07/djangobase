from django.shortcuts import render

def index(request):
    contexto = {
        'nome': 'Raphael',
        'idade': '18',
        'frutas': ['Maçã', 'Banana', 'Laranja', 'Uva'],
        'dono': 'Raphael',
    }
    return render(request, 'cadastro/index.html', contexto)

def contato(request):
    contexto = {
        'dono': 'Raphael',
    }
    return render(request, 'cadastro/contato.html', contexto)