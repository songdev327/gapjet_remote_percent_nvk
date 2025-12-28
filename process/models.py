#models.py
from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth import get_user_model


class Process(models.Model):
    class Meta:
        db_table = 'process'
        ordering = ['product']

    product = models.CharField(max_length=50)
    process = models.CharField(max_length=50)
    path_excel = models.CharField(max_length=200)
    # username_pc = models.CharField(max_length=100)
    # password_pc = models.CharField(max_length=100)

    column_avg_taper_bottom = models.IntegerField(default=1)
    column_avg_taper_top = models.IntegerField(default=1)
    column_avg = models.IntegerField(default=1)
    

    top_system_no = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    top_macro = models.IntegerField(validators=[MinValueValidator(1)])
    bottom_system_no = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    bottom_macro = models.IntegerField(validators=[MinValueValidator(1)])
    deviate_system_no = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    deviate_macro = models.IntegerField(validators=[MinValueValidator(1)])

    correction_rate = models.FloatField(default=1)

    cnc_system_no = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)],default=1 )
    cnc_macro = models.IntegerField(default=0)
    app_macro = models.FloatField(default=0.0)

    percent_validation_input_top = models.FloatField(default=0.0)

    percent_validation_input_bottom = models.FloatField(default=0.0)
    
    percent_validation_input = models.FloatField(default=0.0)

    decimal_macro_position = models.IntegerField(default=0)

    author = models.ForeignKey(get_user_model(), on_delete=models.DO_NOTHING, )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product + ' - ' + self.process

