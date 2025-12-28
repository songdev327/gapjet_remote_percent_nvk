#forms.py
from django import forms
from .models import Offset
from django.utils import timezone
from machines.models import Machine


class OffsetForm(forms.ModelForm):
    class Meta:
        model = Offset
        fields = [
            'deviate_offset',
            'top_offset',
            'bottom_offset',
            'stop_machine',
            # 'angle_l_offset',
            # 'angle_r_offset'
        ]

        widgets = {
            'deviate_offset': forms.NumberInput(attrs={'placeholder': 0.0}),
            'top_offset': forms.NumberInput(attrs={'placeholder': 0.0}),
            'bottom_offset': forms.NumberInput(attrs={'placeholder': 0.0}),

        }


class SearchDataForm(forms.Form):
    start_year = 2022
    end_year = timezone.now().year
    years = [(year, year) for year in reversed((start_year, end_year))]
    years.insert(0, (0, ''))
    YEAR_CHOICES = tuple(years)

    months = [(month, month) for month in range(1, 13)]
    months.insert(0, (0, ''))
    MONTH_CHOICES = tuple(months)

    days = [(day, day) for day in range(1, 32)]
    days.insert(0, ('', ''))
    DAY_CHOICES = tuple(days)

    machines = [(i.id, i.name) for i in Machine.objects.all()]
    machines.insert(0, (0, ''))
    MACHINE_CHOICES = tuple(machines)

    year = forms.ChoiceField(
        label='year',
        required=False,
        choices=YEAR_CHOICES
    )
    month = forms.ChoiceField(
        label='month',
        required=False,
        choices=MONTH_CHOICES
    )
    day = forms.ChoiceField(
        label='day',
        required=False,
        choices=DAY_CHOICES
    )

    machine = forms.ChoiceField(
        label='Machine',
        required=False,
        choices=MACHINE_CHOICES
    )

