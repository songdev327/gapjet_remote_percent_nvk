from django import forms
from .models import Machine


class MachineForm(forms.ModelForm):
    class Meta:
        model = Machine
        fields = [
            'name',
            'ipaddress',
            'process',
            'stop_system_no',
            'stop_address_type',
            'stop_address_no',
            'max_validation_input',
            'min_validation_input'
        ]

        widgets = {
            'stop_system_no': forms.NumberInput(attrs={'placeholder': 1}),
            'stop_address_no': forms.NumberInput(attrs={'placeholder': 0.0}),
            'max_validation_input': forms.NumberInput(attrs={'placeholder': 1}),
            'min_validation_input': forms.NumberInput(attrs={'placeholder': -1}),
        }
