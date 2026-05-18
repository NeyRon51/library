from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('history/', views.history_list, name='history_list'),
    path('favorite/<int:pk>/', views.add_to_favorite, name='add_to_favorite'),
    path('pdf/<int:pk>/', views.download_pdf, name='download_pdf'),
]