#forms.py
from django import forms
from .models import Process


class ProcessForm(forms.ModelForm):
    class Meta:
        model = Process
        fields = [
            'product',
            'process',
            'path_excel',
            # 'username_pc',
            # 'password_pc',
            'column_avg_taper_bottom',
            'column_avg_taper_top',
            'column_avg',
            'top_system_no',
            'top_macro',
            'bottom_system_no',
            'bottom_macro',
            'deviate_system_no',
            'deviate_macro',
            'correction_rate',
            'cnc_system_no',
            'cnc_macro',
            'app_macro',
            'percent_validation_input_top',
            'percent_validation_input_bottom',
            'percent_validation_input',
            'decimal_macro_position'

        ]

        widgets = {
            'app_macro': forms.NumberInput(attrs={
                'step': '0.0000',
                'class': 'form-control',
            }),
            
            'percent_validation_input_bottom': forms.NumberInput(attrs={'placeholder': 0.0}),
            'percent_validation_input_top': forms.NumberInput(attrs={'placeholder': 0.0}),
            'percent_validation_input': forms.NumberInput(attrs={'placeholder': 0.0}),
            'decimal_macro_position': forms.NumberInput(attrs={'placeholder': 0}),
        }

    def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            # 👉 ตรวจว่ามี instance ที่โหลดมาจาก database หรือไม่
            if self.instance and self.instance.app_macro is not None:
                # จัดรูปแบบให้แสดง 4 ตำแหน่งทศนิยม
                self.initial['app_macro'] = f"{self.instance.app_macro:.4f}"

