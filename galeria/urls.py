from django.urls import path
from galeria.views import index
from galeria.views import imagem
from galeria.views import imagem1
from galeria.views import imagem2
from galeria.views import imagem3
from galeria.views import imagem4
from galeria.views import imagem5
from galeria.views import imagem6
from galeria.views import imagem7


urlpatterns = [
    path('',index, name='index'),
    path('imagem/', imagem, name='imagem'),
    path('imagem1/', imagem1, name='imagem1'),
    path('imagem2/', imagem2, name='imagem2'),
    path('imagem3/', imagem3, name='imagem3'),
    path('imagem4/', imagem4, name='imagem4'),
    path('imagem5/', imagem5, name='imagem5'),
    path('imagem6/', imagem6, name='imagem6'),
    path('imagem7/', imagem7, name='imagem7'),
]
