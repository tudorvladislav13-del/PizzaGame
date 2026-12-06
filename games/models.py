
from django.db import models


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
        blank=True
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Игра"
        verbose_name_plural = "Игры"


class GameScreenshot(models.Model):
    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name='screenshots'
    )

    image = models.ImageField(
        upload_to='screenshots/'
    )

    def __str__(self):
        return f"Скриншот — {self.game.title}"

    class Meta:
        verbose_name = "Скриншот"
        verbose_name_plural = "Скриншоты"
        ordering = ['id']


class Achievement(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=255)
    icon = models.CharField(max_length=20, default='🏆')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Достижение"
        verbose_name_plural = "Достижения"


class UserAchievement(models.Model):
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        related_name='achievements'
    )

    achievement = models.ForeignKey(
        Achievement,
        on_delete=models.CASCADE,
        related_name='users'
    )

    unlocked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'achievement')
        verbose_name = "Полученное достижение"
        verbose_name_plural = "Полученные достижения"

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
        verbose_name = "Избранная игра"
        verbose_name_plural = "Избранные игры"

    def __str__(self):
        return f"{self.user.username} — {self.game.title}"
