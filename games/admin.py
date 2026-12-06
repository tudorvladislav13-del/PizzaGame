
from django.contrib import admin
from .models import Game, GameScreenshot


class GameScreenshotInline(admin.TabularInline):
    model = GameScreenshot
    extra = 3


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'platform')
    search_fields = ('title', 'genre')
    list_filter = ('genre', 'platform')
    inlines = [GameScreenshotInline]


@admin.register(GameScreenshot)
class GameScreenshotAdmin(admin.ModelAdmin):
    list_display = ('game', 'id')
    list_filter = ('game',)
