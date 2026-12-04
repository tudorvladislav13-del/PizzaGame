
from django.shortcuts import render, get_object_or_404
from .models import Game


def home(request):
    games = Game.objects.all()
    return render(request, 'games/home.html', {'games': games})


def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)
    return render(request, 'games/game_detail.html', {'game': game})
