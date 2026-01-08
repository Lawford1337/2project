from django.urls import path
from . import views

urlpatterns = [
    path('genres/', views.genre_list_create, name='genre_list_create'),
    path('genres/<int:pk>/', views.genre_detail, name='genre_detail'),
    path('movies/', views.movie_list_create, name='movie_list_create'),
    path('movies/<int:pk>/',views.movie_detail, name='genre_detail'),
]