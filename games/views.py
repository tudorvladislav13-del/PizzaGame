
from django.shortcuts import render, get_object_or_404, redirect
from django.db import models
from django.http import JsonResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Game, Favorite, Achievement, UserAchievement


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

    favorite_ids = []
    if request.user.is_authenticated:
        favorite_ids = list(
            Favorite.objects.filter(user=request.user)
            .values_list('game_id', flat=True)
        )

    return render(request, 'games/all_games.html', {
        'games': games,
        'selected_platform': platform,
        'favorite_ids': favorite_ids,
    })


@login_required
def favorites(request):
    games = Game.objects.filter(
        favorited_by__user=request.user
    ).order_by('title')

    return render(request, 'games/favorites.html', {
        'games': games
    })


@login_required
def toggle_favorite(request, game_id):
    if request.method != 'POST':
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': False,
                'message': 'Недопустимый запрос.'
            }, status=405)

        return redirect('all_games')

    game = get_object_or_404(Game, id=game_id)

    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        game=game
    )

    if not created:
        favorite.delete()
        is_favorite = False
        message = 'Игра удалена из избранного.'
        messages.info(request, message)
    else:
        is_favorite = True
        message = 'Игра добавлена в избранное.'
        messages.success(request, message)

        favorite_count = Favorite.objects.filter(
            user=request.user
        ).count()

        if favorite_count >= 5:
            achievement = Achievement.objects.filter(
                title='Коллекционер'
            ).first()

            if achievement:
                UserAchievement.objects.get_or_create(
                    user=request.user,
                    achievement=achievement
                )

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'is_favorite': is_favorite,
            'message': message,
        })

    return redirect(request.META.get('HTTP_REFERER', 'all_games'))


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
            user = form.save()

            achievement = Achievement.objects.filter(
                title='Первый шаг'
            ).first()

            if achievement:
                UserAchievement.objects.get_or_create(
                    user=user,
                    achievement=achievement
                )

            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'games/register.html', {
        'form': form
    })


@login_required
def profile(request):
    return render(request, 'games/profile.html')
