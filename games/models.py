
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
            ('both', 'ПК и телефон'),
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

    pc_download_url = models.URLField(
        blank=True,
        verbose_name='Ссылка для скачивания на ПК'
    )

    mobile_download_url = models.URLField(
        blank=True,
        verbose_name='Ссылка для скачивания на Android'
    )

    def clean(self):
        super().clean()

        allowed_extensions = {
            'pc': ['.zip', '.exe'],
            'mobile': ['.apk'],
            'both': ['.zip', '.exe', '.apk'],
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

        urls_to_check = [
            ('download_url', self.download_url),
            ('pc_download_url', self.pc_download_url),
            ('mobile_download_url', self.mobile_download_url),
        ]

        for field, url in urls_to_check:
            if not url:
                continue

            url_path = unquote(urlparse(url).path)
            extension = Path(url_path).suffix.lower()

            if field == 'pc_download_url':
                valid_extensions = ['.zip', '.exe']
            elif field == 'mobile_download_url':
                valid_extensions = ['.apk']
            else:
                valid_extensions = allowed

            if extension not in valid_extensions:
                raise ValidationError({
                    field: 'Неподходящий формат файла для этой платформы.'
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
