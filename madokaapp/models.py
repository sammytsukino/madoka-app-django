from datetime import date

from django.db import models
from django.core.validators import (
    MinLengthValidator,
    MaxLengthValidator,
    MinValueValidator,
    MaxValueValidator,
)


class MagicalGirl(models.Model):
    WEAPON_CHOICES = [
        ('Bow', 'Bow'),
        ('Spear', 'Spear'),
        ('Sword', 'Sword'),
        ('Gun', 'Gun'),
        ('Shield', 'Shield'),
        ('Other', 'Other'),
    ]
    name = models.CharField(
        max_length=50,
        validators=[
            MinLengthValidator(2, message='Name must be at least 2 characters long'),
            MaxLengthValidator(50, message='Name must not exceed 50 characters'),
        ]
    )
    soul_gem_color = models.CharField(
        max_length=30,
        validators=[
            MinLengthValidator(2, message='Color must be at least 2 characters long'),
            MaxLengthValidator(30, message='Color must not exceed 30 characters'),
        ]
    )
    weapon = models.CharField(max_length=10, choices=WEAPON_CHOICES)
    wish = models.CharField(
        max_length=200,
        default='Not recorded',
        blank=True,
        validators=[MaxLengthValidator(200, message='Wish must not exceed 200 characters')]
    )
    is_witch = models.BooleanField(default=False)
    power_level = models.IntegerField(
        default=10,
        validators=[
            MinValueValidator(1, message='Minimum power level is 1'),
            MaxValueValidator(100, message='Maximum power level is 100'),
        ]
    )
    contract_date = models.DateField(default=date.today, blank=True)

    def __str__(self):
        return self.name


class Witch(models.Model):
    BARRIER_CHOICES = [
        ('Labyrinth', 'Labyrinth'),
        ('Pocket', 'Pocket'),
        ('Reality', 'Reality'),
        ('Other', 'Other'),
    ]
    name = models.CharField(
        max_length=60,
        validators=[
            MinLengthValidator(2, message='Name must be at least 2 characters long'),
            MaxLengthValidator(60, message='Name must not exceed 60 characters'),
        ]
    )
    barrier_type = models.CharField(max_length=20, choices=BARRIER_CHOICES)
    danger_level = models.IntegerField(
        default=5,
        validators=[
            MinValueValidator(1, message='Minimum danger level is 1'),
            MaxValueValidator(10, message='Maximum danger level is 10'),
        ]
    )
    defeated = models.BooleanField(default=False)
    magical_girl = models.ForeignKey(
        MagicalGirl,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='witches'
    )
    first_appearance = models.DateField(null=True, blank=True)
    last_seen = models.DateField(default=date.today, blank=True)

    def __str__(self):
        return self.name


class Familiar(models.Model):
    CREATURE_TYPE_CHOICES = [
        ('Minion', 'Minion'),
        ('Elite', 'Elite'),
        ('Boss', 'Boss'),
        ('Other', 'Other'),
    ]
    name = models.CharField(
        max_length=40,
        validators=[
            MinLengthValidator(1, message='Name must be at least 1 character long'),
            MaxLengthValidator(40, message='Name must not exceed 40 characters'),
        ]
    )
    witch = models.ForeignKey(
        Witch,
        on_delete=models.CASCADE,
        related_name='familiars'
    )
    creature_type = models.CharField(max_length=10, choices=CREATURE_TYPE_CHOICES)
    strength = models.IntegerField(
        default=5,
        validators=[
            MinValueValidator(0, message='Minimum strength is 0'),
            MaxValueValidator(100, message='Maximum strength is 100'),
        ]
    )
    is_evolved = models.BooleanField(default=False)
    created_at = models.DateField(default=date.today)

    def __str__(self):
        return self.name
