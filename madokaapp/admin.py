from django.contrib import admin
from .models import MagicalGirl, Witch, Familiar


@admin.register(MagicalGirl)
class MagicalGirlAdmin(admin.ModelAdmin):
    list_display = ['name', 'soul_gem_color', 'weapon', 'power_level', 'is_witch']


@admin.register(Witch)
class WitchAdmin(admin.ModelAdmin):
    list_display = ['name', 'barrier_type', 'danger_level', 'defeated', 'magical_girl']


@admin.register(Familiar)
class FamiliarAdmin(admin.ModelAdmin):
    list_display = ['name', 'witch', 'creature_type', 'strength', 'is_evolved']
