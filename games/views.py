
from django.shortcuts import render, get_object_or_404, redirect
from django.db import models
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

from .models import Game


def home(request):
    games = Game.objects.order_by('-id')[:3]
    return render(request, 'games/home.html', {
        'games': games
    })



def all_games(request):
    platform = request.GET.get('platform', 'all')

    games = Game.objects.all()

    if platform in ['pc', 'mobile']:
        games = games.filter(platform=platform)

    games = games.order_by('title', 'id')

    return render(request, 'games/all_games.html', {
        'games': games,
        'selected_platform': platform,
    })



def favorites(request):
    games = Game.objects.all()
    return render(request, 'games/favorites.html', {
        'games': games
    })


def categories(request):
    genres = (
        Game.objects
        .exclude(genre__exact='')
        .values('genre')
        .annotate(game_count=models.Count('id'))
        .order_by('genre')
    )

    popular_games = Game.objects.order_by('-id')[:3]

    return render(request, 'games/categories.html', {
        'genres': genres,
        'popular_games': popular_games,
        'total_games': Game.objects.count(),
        'total_genres': len(genres),
    })


def category_games(request, genre):
    games = Game.objects.filter(genre__iexact=genre)

    return render(request, 'games/category_games.html', {
        'games': games,
        'genre': genre,
    })


def about(request):
    return render(request, 'games/about.html')


def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)

    return render(request, 'games/game_detail.html', {
        'game': game
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'games/register.html', {
        'form': form
    })
from django.contrib.auth.decorators import login_required


@login_required
def profile(request):
    return render(request, 'games/profile.html')