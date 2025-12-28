from django.urls import path
from .views import MachineListView, MachineCreateView, MachineUpdateView, MachineDeleteView

urlpatterns = [
    path('create', MachineCreateView.as_view(), name='MachineCreate'),
    path('delete/<int:pk>', MachineDeleteView.as_view(), name='MachineDelete'),
    path('update/<int:pk>', MachineUpdateView.as_view(), name='MachineUpdate'),
    path('', MachineListView.as_view(), name='MachineList'),
]

