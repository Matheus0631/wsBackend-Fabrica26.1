import requests
from django.shortcuts import redirect, render, get_object_or_404
from .models import Pokemon
from .forms import PokemonForm

def pokemon_list(request):
    pokemon_list = Pokemon.objects.all()
    return render(request, 'pokedex/index.html', {'pokemons': pokemon_list})

def pokemon_create(request):
    if request.method == 'POST':
        form = PokemonForm(request.POST)
        pokemon = form.save(commit=False)
        nome_buscar = pokemon.Name.lower()
        response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{nome_buscar}')
        if response.status_code == 200:
            data = response.json()
            pokemon.pokedex_id = data['id']
            pokemon.image_url = data['sprites']['front_default']

            pokemon.save()
            return redirect('pokemon_list')
        else:
                form.add_error('Name', 'Pokemon não encontrado na PokeAPI.')    
    else:
        form = PokemonForm()
    return render(request, 'pokedex/pokemon_form.html', {'form': form})

def pokemon_update(request, pk):
    pokemon = get_object_or_404(Pokemon, pk=pk)
    if request.method == 'POST':
        form = PokemonForm(request.POST, instance=pokemon)
        if form.is_valid():
            form.save()
            return redirect('pokemon_list')
    else:
        form = PokemonForm(instance=pokemon)
    return render(request, 'pokedex/pokemon_form.html', {'form': form})

def pokemon_delete(request, pk):
    pokemon = get_object_or_404(Pokemon, pk=pk)
    if request.method == 'POST':
        pokemon.delete()
        return redirect('pokemon_list')
    return render(request, 'pokedex/pokemon_delete.html', {'pokemon': pokemon})

# Create your views here.
