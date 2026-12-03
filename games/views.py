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
def reset_admin_password(request):
    if request.method != "POST":
        return HttpResponse("Method not allowed", status=405)

    secret = request.headers.get("X-Reset-Secret", "")
    expected = os.environ.get("RESET_SECRET", "")

    if not expected or not hmac.compare_digest(secret, expected):
        return HttpResponse("Forbidden", status=403)

    password = request.POST.get("password", "")

    if len(password) < 12:
        return HttpResponse("Password must be at least 12 characters", status=400)

    try:
        user = User.objects.get(username="admin")
    except User.DoesNotExist:
        return HttpResponse("Admin not found", status=404)

    user.set_password(password)
    user.save()

    return HttpResponse("Password changed successfully")