
from .storage import GameFileCloudinaryStorage
from pathlib import Path
from urllib.parse import urlparse, unquote

from django.db import models
from django.core.exceptions import ValidationError


class Game(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    genre = models.CharField(max_length=50)

    platform = models.CharField(
        max_length=10,
        choices=[
            ('pc', 'ПК'),
            ('mobile', 'Телефон'),
        ],
        default='pc'
    )

    image = models.URLField(blank=True)

    game_file = models.FileField(
        upload_to='games/',
        storage=GameFileCloudinaryStorage(),
        blank=True
    )

    download_url = models.URLField(
        blank=True,
        verbose_name='Ссылка для скачивания'
    )

    def clean(self):
        super().clean()

        allowed_extensions = {
            'pc': ['.zip', '.exe'],
            'mobile': ['.apk'],
        }

        allowed = allowed_extensions.get(self.platform, [])

        if self.game_file:
            extension = Path(self.game_file.name).suffix.lower()

            if extension not in allowed:
                raise ValidationError({
                    'game_file': (
                        'Для ПК разрешены ZIP и EXE, '
                        'для телефона — APK.'
                    )
                })

        if self.download_url:
            url_path = unquote(urlparse(self.download_url).path)
            extension = Path(url_path).suffix.lower()

            if extension not in allowed:
                raise ValidationError({
                    'download_url': (
                        'Неподходящий формат файла для выбранной платформы.'
                    )
                })

    def __str__(self):
        return self.title


class GameScreenshot(models.Model):
    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name='screenshots'
    )

    image = models.ImageField(upload_to='screenshots/')

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"Скриншот — {self.game.title}"


class Achievement(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=20, default='🏆')

    def __str__(self):
        return self.title


class UserAchievement(models.Model):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )

    achievement = models.ForeignKey(
        Achievement,
        on_delete=models.CASCADE
    )

    unlocked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'achievement')

    def __str__(self):
        return f"{self.user.username} — {self.achievement.title}"


class Favorite(models.Model):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        related_name='favorite_games'
    )

    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name='favorited_by'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'game')
        verbose_name = 'Избранная игра'
        verbose_name_plural = 'Избранные игры'

    def __str__(self):
        return f"{self.user.username} — {self.game.title}"
