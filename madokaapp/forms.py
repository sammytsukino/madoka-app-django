from django import forms
from .models import MagicalGirl, Witch, Familiar

INPUT_CLASS = 'border-2 border-black px-3 py-2 flex-1'
INPUT_CLASS_W = 'border-2 border-black px-3 py-2 w-24'


class MagicalGirlForm(forms.ModelForm):
    class Meta:
        model = MagicalGirl
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'soul_gem_color': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'weapon': forms.Select(attrs={'class': INPUT_CLASS}),
            'wish': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'power_level': forms.NumberInput(attrs={'class': INPUT_CLASS_W}),
            'is_witch': forms.CheckboxInput(attrs={'class': 'w-5 h-5'}),
            'contract_date': forms.DateInput(attrs={'type': 'date', 'class': INPUT_CLASS}),
        }
        error_messages = {
            'name': {
                'required': 'The magical girl name is required',
                'max_length': 'The name must not exceed 50 characters',
                'min_length': 'The name must be at least 2 characters long',
            },
            'soul_gem_color': {
                'required': 'The soul gem color is required',
            },
            'power_level': {
                'min_value': 'The power level must be at least 1',
                'max_value': 'The power level must not exceed 100',
            },
        }


class WitchForm(forms.ModelForm):
    class Meta:
        model = Witch
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'barrier_type': forms.Select(attrs={'class': INPUT_CLASS}),
            'danger_level': forms.NumberInput(attrs={'class': INPUT_CLASS_W}),
            'defeated': forms.CheckboxInput(attrs={'class': 'w-5 h-5'}),
            'magical_girl': forms.Select(attrs={'class': INPUT_CLASS}),
            'first_appearance': forms.DateInput(attrs={'type': 'date', 'class': INPUT_CLASS}),
            'last_seen': forms.DateInput(attrs={'type': 'date', 'class': INPUT_CLASS}),
        }
        error_messages = {
            'name': {
                'required': 'The witch name is required',
                'max_length': 'The name must not exceed 60 characters',
                'min_length': 'The name must be at least 2 characters long',
            },
            'danger_level': {
                'min_value': 'The danger level must be at least 1',
                'max_value': 'The danger level must not exceed 10',
            },
        }


class FamiliarForm(forms.ModelForm):
    class Meta:
        model = Familiar
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': INPUT_CLASS}),
            'witch': forms.Select(attrs={'class': INPUT_CLASS}),
            'creature_type': forms.Select(attrs={'class': INPUT_CLASS}),
            'strength': forms.NumberInput(attrs={'class': INPUT_CLASS_W}),
            'is_evolved': forms.CheckboxInput(attrs={'class': 'w-5 h-5'}),
            'created_at': forms.DateInput(attrs={'type': 'date', 'class': INPUT_CLASS}),
        }
        error_messages = {
            'name': {
                'required': 'The familiar name is required',
                'max_length': 'The name must not exceed 40 characters',
                'min_length': 'The name must be at least 1 character long',
            },
            'witch': {
                'required': 'The familiar must belong to a witch',
            },
            'strength': {
                'min_value': 'The strength must be at least 0',
                'max_value': 'The strength must not exceed 100',
            },
        }
