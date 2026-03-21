import requests
from django.shortcuts import redirect, render, get_object_or_404
from .models import Pokemon
from .forms import PokemonForm

def pokemon_list(request):
    pokemon_list = Pokemon.objects.all()
    return render(request, 'pokedex/index.html', {'pokemons': pokemon_list})

def pokemon_create(request):
    total_no_time = Pokemon.objects.count()

    if request.method == 'POST':
        form = PokemonForm(request.POST)

        if total_no_time >= 6:
            form = PokemonForm(request.POST)

        elif form.is_valid():
            nome_pokemon = form.cleaned_data['Name'].lower().strip()
            response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{nome_pokemon}')
            
            if response.status_code == 200:
                dados = response.json()
                pokemon = form.save(commit=False)
                pokemon.Name = nome_pokemon.capitalize()
                pokemon.pokedex_id = dados['id']
                pokemon.Type = dados['types'][0]['type']['name'].capitalize()
                pokemon.image_url = dados['sprites']['front_default']
                pokemon.save()
                return redirect('pokemon_list')
            else:
                form.add_error('Name', 'Pokémon não encontrado na PokéAPI.')
    else:
        form = PokemonForm()

    return render(request, 'pokedex/pokemon_form.html', {'form': form, 'time_cheio': total_no_time >= 6})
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
