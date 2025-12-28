import csv
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import HttpResponse
from .macroReader import run_java_readMacro_file
from .validator import validate_offset
from .models import Offset
from .forms import OffsetForm, SearchDataForm
from machines.models import Machine
from .offset import execute_offset
from .mc_status_check import can_machine_input_state
from django.shortcuts import render
import math
import urllib.parse
from django.conf import settings

from django.views import View
from django.http import JsonResponse
import pandas as pd
import os
import logging


logger = logging.getLogger(__name__)


class MachineSelectView(LoginRequiredMixin, ListView):
    template_name = 'SelectMachine.html'
    model = Machine
    ordering = 'name'
    login_url = reverse_lazy('login')


class OffsetCreateView(LoginRequiredMixin, CreateView):
    template_name = 'OffsetInput.html'
    model = Offset
    form_class = OffsetForm
    login_url = reverse_lazy('login')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        machine = Machine.objects.get(pk=self.kwargs.get('machine_id'))
        process = machine.process

         # คำนวณ % Off set คูณด้วย 100 และแปลงเป็นจำนวนเต็ม
        percent_validation_input_adjusted_bottom = int(process.percent_validation_input_bottom * 100)
        percent_validation_input_adjusted_top = int(process.percent_validation_input_top * 100)
        percent_validation_input_adjusted = int(process.percent_validation_input * 100)

        current_top_value = run_java_readMacro_file(ipaddress=machine.ipaddress, system_no=process.top_system_no, macro_no=process.top_macro)
        context['current_top'] = current_top_value
        current_bottom_value = run_java_readMacro_file(ipaddress=machine.ipaddress, system_no=process.bottom_system_no, macro_no=process.bottom_macro)
        context['current_bottom'] = current_bottom_value
        current_deviate_value = run_java_readMacro_file(ipaddress=machine.ipaddress, system_no=process.deviate_system_no, macro_no=process.deviate_macro)
        context['current_deviate'] = current_deviate_value
        current_cnc_value = run_java_readMacro_file(ipaddress=machine.ipaddress, system_no=process.cnc_system_no, macro_no=process.cnc_macro)
        context['current_cnc'] = current_cnc_value
        context['machine'] = machine
        context['process'] = process

        context['percent_validation_adjusted_bottom'] = percent_validation_input_adjusted_bottom  # เพิ่มตัวแปรนี้
        context['percent_validation_adjusted_top'] = percent_validation_input_adjusted_top  # เพิ่มตัวแปรนี้
        context['percent_validation_adjusted'] = percent_validation_input_adjusted  # เพิ่มตัวแปรนี้

        return context

    def form_valid(self, form):
        qrySet = form.save(commit=False)
        machine = Machine.objects.get(pk=self.kwargs.get('machine_id'))
        process = machine.process
        qrySet.machine = machine
        qrySet.process = process
        qrySet.author = self.request.user

        # input value check
        if not validate_offset(qrySet):
            messages.error(self.request, 'Make sure this value is greater than or equal to ' + str(machine.max_validation_input) + ' and les than or equal to ' + str(machine.min_validation_input))
            return super().form_invalid(form)

        # machine status check
        # if machine.status_check_enable:
        #     if not can_machine_input_state(machine.ipaddress, machine.input_status_system_no, machine.input_status_address_type, machine.input_status_address):
        #         messages.error(self.request, 'The machine is not in a state where it is allowed to enter a offset')
        #         return super().form_invalid(form)

        offset_result = execute_offset(qrySet)
        if offset_result == 0:
            qrySet.save()
            messages.info(self.request, 'Successfully entered')
            return super().form_valid(form)
        elif offset_result == -1:
            messages.error(self.request, 'The file to start the program could not found')
            return super().form_invalid(form)
        elif offset_result == 1:
            messages.error(self.request, 'Could not connected machine')
            return super().form_invalid(form)
        elif offset_result == 2:
            messages.error(self.request, 'input value could not be recognize')
            return super().form_invalid(form)
        elif offset_result == 3:
            messages.error(self.request, 'An problem occurred during communication with the machine')
            return super().form_invalid(form)
        else:
            messages.error(self.request, 'Unknown error')
            return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy('OffsetMachineSelect')


class OffsetHistoryView(ListView):
    template_name = 'OffsetHistory.html'
    model = Offset
    ordering = '-created_at'
    paginate_by = 50

    def get_queryset(self):
        query_set = super().get_queryset()
        self.form = form = SearchDataForm(self.request.GET or None)

        if form.is_valid():
            year = form.cleaned_data.get('year')
            if year and year != '0':
                query_set = query_set.filter(created_at__year=year)

            month = form.cleaned_data.get('month')
            if month and month != '0':
                query_set = query_set.filter(created_at__month=month)

            day = form.cleaned_data.get('day')
            if day and day != '0':
                query_set = query_set.filter(created_at__day=day)

            machine = form.cleaned_data.get('machine')
            if machine and machine != '0':
                query_set = query_set.filter(machine=machine)

        return query_set

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = self.form
        return context


def CorrectionExport(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="correctionData.csv"'
    response.write(u'\ufeff'.encode('utf-8'))
    writer = csv.writer(response)
    header = ['Time', 'Machine', 'Process', 'Deviate', 'Top', 'Bottom', 'Stop machine', 'author']
    writer.writerow(header)

    year = request.GET.get('year')
    month = request.GET.get('month')
    day = request.GET.get('day')
    machine = request.GET.get('machine')

    posts = Offset.objects.all()
    if year and year != '0':
        posts = posts.filter(entered_time__year=year)
    if month and month != '0':
        posts = posts.filter(entered_time__month=month)
    if day and day != '0':
        posts = posts.filter(entered_time__day=day)
    if machine and machine != '0':
        posts = posts.filter(machine=machine)
    for data in posts:
        formatted_time = data.created_at.strftime('%Y-%m-%d %H:%M:%S')
        writer.writerow([
            formatted_time, data.machine, data.process, data.deviate_offset, data.top_offset,
            data.bottom_offset, data.stop_machine, data.author
         ])
    return response

def TestOffsetInput(request):
    return render(request, 'TestOffsetInput.html')



import pandas as pd
import os
import logging
from django.http import JsonResponse
from django.views import View
from urllib.parse import unquote
import io
import xlrd

logger = logging.getLogger(__name__)

class FetchExcelDataView(View):
    def get(self, request, machine_id):  
        try:
            # ดึงข้อมูล path_excel และคอลัมน์ต่างๆ จากฐานข้อมูล
            machine = Machine.objects.get(id=machine_id)
            process = machine.process
            excel_path = process.path_excel  # ดึง path_excel จากโมเดล Process

            # ดึงค่าคอลัมน์จาก Process model
            column_bottom = process.column_avg_taper_bottom
            column_top = process.column_avg_taper_top
            column_avg = process.column_avg

            # รับค่าจาก request
            sheet_name = request.GET.get('sheet_name', '')
            machine_name = request.GET.get('machine_name', '')
            product_name = request.GET.get('product_name', '')

            # ถอดรหัส path จาก URL
            excel_path = unquote(excel_path)

            # แก้ไข path ให้ถูกต้อง
            full_path = os.path.normpath(excel_path).replace("\\", "/")
            logger.debug(f'Received Excel Path: {excel_path}')
            logger.debug(f'Full Path after normalization: {full_path}')

            # ตรวจสอบว่าไฟล์มีอยู่จริงหรือไม่
            if not os.path.exists(full_path):
                return JsonResponse({'error': 'The specified file does not exist.'}, status=404)
        

            # เปิดไฟล์ Excel
            df = pd.read_excel(full_path, sheet_name=sheet_name, header=None)

            # ตรวจสอบว่าคอลัมน์ที่ร้องขออยู่ในช่วงของ DataFrame หรือไม่
            if df.shape[1] <= max(column_bottom, column_top, column_avg):
                return JsonResponse({'error': 'The columns requested are out of range for the given sheet.'}, status=400)

            # ค้นหาชื่อเครื่องในแถวที่ 1 ถึง 100
            row_number = None
            for row in range(200):
                if df.shape[0] > row:
                    row_data = df.iloc[row, :]
                    if str(row_data.iloc[0]).strip() == machine_name.strip():
                        row_number = row
                        break

            if row_number is None:
                return JsonResponse({'error': 'Machine name not found in the first 100 rows.'}, status=400)

            row_data = df.iloc[row_number, :]
            bottom_offset = row_data.iloc[column_bottom] if df.shape[1] > column_bottom else None
            top_offset = row_data.iloc[column_top] if df.shape[1] > column_top else None
            deviate_offset = row_data.iloc[column_avg] if df.shape[1] > column_avg else None

            bottom_offset = None if (bottom_offset is None or pd.isna(bottom_offset)) else bottom_offset
            top_offset = None if (top_offset is None or pd.isna(top_offset)) else top_offset
            deviate_offset = None if (deviate_offset is None or pd.isna(deviate_offset)) else deviate_offset

            data = {
                'bottom_offset': bottom_offset,
                'top_offset': top_offset,
                'deviate_offset': deviate_offset
            }

            return JsonResponse(data)

        except FileNotFoundError as fnf_error:
            logger.error(f'File not found: {str(fnf_error)}')
            return JsonResponse({'error': f'File not found: {str(fnf_error)}'}, status=404)

        except ValueError as ve:
            logger.error(f'Sheet name "{sheet_name}" not found or invalid. {str(ve)}')
            return JsonResponse({'error': f'Sheet name "{sheet_name}" not found or invalid. {str(ve)}'}, status=400)

        except Exception as e:
            logger.error(f'Error fetching Excel data: {str(e)}')
            return JsonResponse({'error': f'Error fetching Excel data: {str(e)}'}, status=500)


