from django.urls import path
from .views import pokemon_list, pokemon_create, pokemon_update

urlpatterns = [
    path('list/', pokemon_list, name='pokemon_list'),
    path('create/', pokemon_create, name='pokemon_create'),
    path('update/<int:pk>/', pokemon_update, name='pokemon_update'), 
]