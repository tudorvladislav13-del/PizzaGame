
from django.contrib import admin
from .models import (
    Game,
    GameScreenshot,
    Achievement,
    UserAchievement,
    Favorite
)


class GameScreenshotInline(admin.TabularInline):
    model = GameScreenshot
    extra = 3


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'genre',
        'platform',
    )

    search_fields = ('title', 'genre')

    list_filter = ('genre', 'platform')

    inlines = [GameScreenshotInline]

    fieldsets = (
        ('Основная информация', {
            'fields': (
                'title',
                'description',
                'genre',
                'platform',
                'image',
            )
        }),
        ('Скачивание игры', {
            'fields': (
                'pc_download_url',
                'mobile_download_url',
                'download_url',
                'game_file',
            ),
            'description': (
                'Укажи отдельные ссылки для ПК и Android. '
                'Для больших файлов используй GitHub Releases. '
                'Не загружай большие файлы повторно в Cloudinary.'
            )
        }),
    )


@admin.register(GameScreenshot)
class GameScreenshotAdmin(admin.ModelAdmin):
    list_display = ('game', 'id')
    list_filter = ('game',)


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'description')
    search_fields = ('title', 'description')


@admin.register(UserAchievement)
class UserAchievementAdmin(admin.ModelAdmin):
    list_display = ('user', 'achievement', 'unlocked_at')
    list_filter = ('achievement',)
    search_fields = ('user__username', 'achievement__title')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'game', 'created_at')
    list_filter = ('game',)
    search_fields = ('user__username', 'game__title')
