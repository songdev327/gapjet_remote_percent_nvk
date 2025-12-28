from django.views.generic import ListView, UpdateView, DeleteView, CreateView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Machine
from .forms import MachineForm


class SuperuserRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser


class MachineListView(SuperuserRequiredMixin, ListView):
    template_name = 'MachineList.html'
    model = Machine
    paginate_by = 30
    ordering = 'name'
    login_url = reverse_lazy('login')

    def get_queryset(self):
        return Machine.objects.order_by('name')


class MachineCreateView(SuperuserRequiredMixin, CreateView):
    model = Machine
    form_class = MachineForm
    template_name = 'MachineCreate.html'
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        qrySet = form.save(commit=False)
        qrySet.author = self.request.user
        qrySet.save()
        return super(MachineCreateView, self).form_valid(form)

    def get_success_url(self):
        return reverse_lazy('MachineList')


class MachineDeleteView(SuperuserRequiredMixin, DeleteView):
    template_name = 'MachineDelete.html'
    model = Machine
    context_object_name = 'machine'
    login_url = reverse_lazy('login')
    success_url = reverse_lazy('MachineList')


class MachineUpdateView(SuperuserRequiredMixin, UpdateView):
    template_name = 'MachineUpdate.html'
    model = Machine
    login_url = reverse_lazy('login')
    form_class = MachineForm

    def form_valid(self, form):
        qrySet = form.save(commit=False)
        qrySet.author = self.request.user
        qrySet.save()
        return super(MachineUpdateView, self).form_valid(form)

    def get_success_url(self):
        return reverse_lazy('MachineList')
