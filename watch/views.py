from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic

from .models import Work
from .forms import WorkForm


def home(request):
    return render(request, 'home.html')


def work_list(request):
    return render(request, 'watch/work_list.html')


def work_detail(request, work_id):
    return render(request, 'watch/work_detail.html')


def want_list(request):
    return render(request, 'watch/work_list.html')


def watching_list(request):
    return render(request, 'watch/work_list.html')


def watched_list(request):
    return render(request, 'watch/work_list.html')


class WorkCreateView(generic.CreateView):
    model = Work
    form_class = WorkForm
    template_name = 'watch/work_form.html'
    success_url = reverse_lazy('watch:work_list')