from django.urls import path
from .views import SoundListView, SoundDetailView

urlpatterns = [
    # Listar todos os sons ou criar um novo
    path('', SoundListView.as_view(), name='sound-list'),  

    # Detalhes, atualizar ou deletar um som específico
    path('<int:pk>/', SoundDetailView.as_view(), name='sound-detail'),
]
