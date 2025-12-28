#models.py
from django.db import models
from django.contrib.auth import get_user_model
# Create your models here.


class Offset(models.Model):
    class Meta:
        db_table = 'offsets'
        ordering = ['machine', 'created_at']

    machine = models.ForeignKey(
        'machines.Machine',
        on_delete=models.DO_NOTHING,
    )

    process = models.ForeignKey(
        'process.Process',
        on_delete=models.DO_NOTHING,
    )

    deviate_offset = models.FloatField()

    top_offset = models.FloatField()

    bottom_offset = models.FloatField()

    # angle_l_offset = models.FloatField(default=0)

    # angle_r_offset = models.FloatField(default=0)

    stop_machine = models.BooleanField(default=False)

    author = models.ForeignKey(
        get_user_model(),
        on_delete=models.DO_NOTHING,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.machine) + "-" + str(self.created_at)
