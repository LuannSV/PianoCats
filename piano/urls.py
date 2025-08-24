from django.urls import path
from .views import KeyPlayView, RecordListView, RecordDetailView

urlpatterns = [
    # Registrar o toque de uma tecla
    path('keys/play/', KeyPlayView.as_view(), name='key-play'),

    # Listar todas as gravações ou criar uma nova
    path('records/', RecordListView.as_view(), name='record-list'),

    # Detalhes, atualizar ou deletar uma gravação específica
    path('records/<int:pk>/', RecordDetailView.as_view(), name='record-detail'),
]
