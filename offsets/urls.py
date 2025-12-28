from django.urls import path
from .views import MachineSelectView, OffsetCreateView, OffsetHistoryView, CorrectionExport, TestOffsetInput, FetchExcelDataView

urlpatterns = [
    path('selectMachine', MachineSelectView.as_view(), name='OffsetMachineSelect'),
    path('create/<int:machine_id>/', OffsetCreateView.as_view(), name='OffsetCreate'),
    path('create/<int:machine_id>/fetch-excel-data/', FetchExcelDataView.as_view(), name='fetch_excel_data'),
    path('history', OffsetHistoryView.as_view(), name='offsetHistory'),
    path('history/dataExport', CorrectionExport, name='Export'),
    path('testinputoffset/', TestOffsetInput, name='TestOffsetInput'),
    path('fetch-excel-data/', FetchExcelDataView.as_view(), name='fetch_excel_data'),
]
