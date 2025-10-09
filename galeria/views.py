from django.shortcuts import render

def index(request):
    return render(request, 'galeria/index.html')

def imagem(request):
    return render(request, 'galeria/imagem.html')


# Crie ou substitua este trecho no seu arquivo galeria/views.py

def imagem1(request):
    # Lógica para a view 'imagem1'
    return render(request, 'galeria/imagem1.html') 

def imagem2(request):
    # Lógica para a view 'imagem2'
    return render(request, 'galeria/imagem2.html')

def imagem3(request):
    # Lógica para a view 'imagem3'
    return render(request, 'galeria/imagem3.html')


# CORREÇÃO: Mude o nome da função para 'imagem4'
def imagem4(request):
    # Lógica para a view 'imagem4'
    return render(request, 'galeria/imagem4.html')


# CORREÇÃO: Mude o nome da função para 'imagem5'
def imagem5(request):
    # Lógica para a view 'imagem5'
    return render(request, 'galeria/imagem5.html')


# CORREÇÃO: Mude o nome da função para 'imagem6'
def imagem6(request):
    # Lógica para a view 'imagem6'
    return render(request, 'galeria/imagem6.html')


# CORREÇÃO: Mude o nome da função para 'imagem7'
def imagem7(request):
    # Lógica para a view 'imagem7'
    return render(request, 'galeria/imagem7.html')