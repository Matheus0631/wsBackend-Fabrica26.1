import requests
from django.shortcuts import redirect, render
from .models import Pokemon
from .forms import PokemonForm

def pokemon_list(request):
    pokemon_list = Pokemon.objects.all()
    return render(request, 'index.html', {'pokemons': pokemon_list})

def pokemon_create(request):
    if request.method == 'POST':
        form = PokemonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pokemon_list')
    else:
        form = PokemonForm()
    return render(request, 'pokemon_form.html', {'form': form})

def pokemon_update(request, pk):
    pokemon = Pokemon.objects.get(pk=pk)
    if request.method == 'POST':
        form = PokemonForm(request.POST, instance=Pokemon)
        if form.is_valid():
            form.save()
            return redirect('pokemon_list')
    else:
        form = PokemonForm(instance=Pokemon)
    return render(request, 'pokemon_form.html', {'form': form})

# Create your views here.
