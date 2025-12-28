# from django.urls import path
# from .views import ProcessCreateView, ProcessListView, ProcessUpdateView, ProcessDeleteView


# urlpatterns = [
#     path('create', ProcessCreateView.as_view(), name='ProcessCreate'),
#     path('delete/<int:pk>', ProcessDeleteView.as_view(), name='ProcessDelete'),
#     path('update/<int:pk>', ProcessUpdateView.as_view(), name='ProcessUpdate'),
#     path('', ProcessListView.as_view(), name='ProcessList'),
# ]

from django.urls import path
from .views import ProcessCreateView, ProcessListView, ProcessUpdateView, ProcessDeleteView
from . import views


urlpatterns = [
    path('create', ProcessCreateView.as_view(), name='ProcessCreate'),
    path('delete/<int:pk>', ProcessDeleteView.as_view(), name='ProcessDelete'),
    path('update/<int:pk>', ProcessUpdateView.as_view(), name='ProcessUpdate'),
    path('', ProcessListView.as_view(), name='ProcessList'),
    path('update/path-by-product/', views.update_process_path_by_product, name='update_process_path_by_product'),
]

