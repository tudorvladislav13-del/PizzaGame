from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from .models import Game
import os
import hmac


def home(request):
    games = Game.objects.all()
    return render(request, 'games/home.html', {'games': games})


@csrf_exempt
def create_admin(request):
    if request.method != "POST":
        return HttpResponse("Method not allowed", status=405)

    secret = request.headers.get("X-Reset-Secret", "")
    expected = os.environ.get("RESET_SECRET", "")

    if not expected or not hmac.compare_digest(secret, expected):
        return HttpResponse("Forbidden", status=403)

    if User.objects.filter(username="admin").exists():
        return HttpResponse("Admin already exists", status=409)

    password = request.POST.get("password", "")

    if len(password) < 12:
        return HttpResponse("Password too short", status=400)

    User.objects.create_superuser(
        username="admin",
        email="admin@example.com",
        password=password
    )

    return HttpResponse("Admin created successfully")