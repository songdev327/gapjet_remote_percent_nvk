from django.db import models
from django.contrib.auth import get_user_model


class Machine(models.Model):
    class Meta:
        db_table = 'machine'
        ordering = ['name']

    name = models.CharField(
        max_length=30,
        unique=True,
        verbose_name='Machine Name'
    )

    ipaddress = models.GenericIPAddressField(
        unique=True,
        verbose_name='ipAddress',
    )

    process = models.ForeignKey(
        'process.Process',
        on_delete=models.DO_NOTHING,
    )

    system_no_choice = (
        (1, 1),
        (2, 2)
    )

    stop_system_no = models.IntegerField(
        verbose_name="systemNo",
        choices=system_no_choice,
        default=system_no_choice[0]
    )

    address_type_choice = (
        ('X', 'X'),
        ('Y', 'Y'),
        ('R', 'R')
    )

    stop_address_type = models.CharField(
        verbose_name="signalType",
        choices=address_type_choice,
        max_length=10,
        default=address_type_choice[0],
    )

    stop_address_no = models.FloatField()

    max_validation_input = models.FloatField()

    min_validation_input = models.FloatField()

    author = models.ForeignKey(
        get_user_model(),
        on_delete=models.DO_NOTHING,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

