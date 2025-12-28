from django.views.generic import ListView, UpdateView, DeleteView, CreateView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Process
from .forms import ProcessForm

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Process  # นำเข้า model ที่ใช้งานในแอป process
import json


class SuperuserRequiredMixin(UserPassesTestMixin):
    def __init__(self):
        self.request = None

    def test_func(self):
        return self.request.user.is_superuser


class ProcessListView(SuperuserRequiredMixin, ListView):
    template_name = 'ProcessList.html'
    model = Process
    paginate_by = 30
    ordering = 'product'
    login_url = reverse_lazy('login')

    def get_queryset(self):
        return Process.objects.order_by('product')


class ProcessCreateView(SuperuserRequiredMixin, CreateView):
    model = Process
    form_class = ProcessForm
    template_name = 'ProcessCreate.html'
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        qrySet = form.save(commit=False)
        qrySet.author = self.request.user
        qrySet.save()
        return super(ProcessCreateView, self).form_valid(form)

    def get_success_url(self):
        return reverse_lazy('ProcessList')


class ProcessDeleteView(SuperuserRequiredMixin, DeleteView):
    template_name = 'ProcessDelete.html'
    model = Process
    context_object_name = 'process'
    login_url = reverse_lazy('login')
    success_url = reverse_lazy('ProcessList')


class ProcessUpdateView(SuperuserRequiredMixin, UpdateView):
    template_name = 'ProcessUpdate.html'
    model = Process
    login_url = reverse_lazy('login')
    form_class = ProcessForm

    def form_valid(self, form):
        qrySet = form.save(commit=False)
        qrySet.auther = self.request.user
        qrySet.save()
        return super(ProcessUpdateView, self).form_valid(form)

    def get_success_url(self):
        return reverse_lazy('ProcessList')
    
@csrf_exempt
def update_process_path_by_product(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            product = data.get('product')
            path_excel = data.get('path_excel')

            # ค้นหา process โดยใช้ product
            process = Process.objects.get(product=product)
            process.path_excel = path_excel  # อัปเดต path_excel
            process.save()  # บันทึกการเปลี่ยนแปลง

            return JsonResponse({'success': True})
        except Process.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Process not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})
