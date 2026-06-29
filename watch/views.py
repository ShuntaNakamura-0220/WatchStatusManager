from django.shortcuts import render

# Create your views here.
from django.shortcuts import render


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