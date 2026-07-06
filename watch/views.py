from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic

from .models import Work
from .forms import WorkForm


def home(request):
    want_count = Work.objects.filter(status='want').count()
    watching_count = Work.objects.filter(status='watching').count()
    watched_count = Work.objects.filter(status='watched').count()
    recent_works = Work.objects.order_by('-id')[:3]

    context = {
        'want_count': want_count,
        'watching_count': watching_count,
        'watched_count': watched_count,
        'recent_works': recent_works,
    }

    return render(request, 'home.html', context)


def work_list(request):
    works = Work.objects.all().order_by('id')

    context = {
        'works': works,
        'page_title': 'All Works',
    }

    return render(request, 'watch/work_list.html', context)


def want_list(request):
    works = Work.objects.filter(status='want').order_by('id')

    context = {
        'works': works,
        'page_title': 'Want to Watch',
    }

    return render(request, 'watch/work_list.html', context)


def watching_list(request):
    works = Work.objects.filter(status='watching').order_by('id')

    context = {
        'works': works,
        'page_title': 'Watching',
    }

    return render(request, 'watch/work_list.html', context)


def watched_list(request):
    works = Work.objects.filter(status='watched').order_by('id')

    context = {
        'works': works,
        'page_title': 'Watched',
    }

    return render(request, 'watch/work_list.html', context)


def work_detail(request, work_id):
    work = get_object_or_404(Work, id=work_id)
    watch_records = work.watchrecord_set.all()

    context = {
        'work': work,
        'watch_records': watch_records,
    }

    return render(request, 'watch/work_detail.html', context)


class WorkCreateView(generic.CreateView):
    model = Work
    form_class = WorkForm
    template_name = 'watch/work_form.html'
    success_url = reverse_lazy('watch:work_list')


class WorkUpdateView(generic.UpdateView):
    model = Work
    form_class = WorkForm
    template_name = 'watch/work_form.html'
    success_url = reverse_lazy('watch:work_list')


class WorkDeleteView(generic.DeleteView):
    model = Work
    success_url = reverse_lazy('watch:work_list')
    object = None

    def get(self, request, *args, **kwargs):
        self.object = Work.objects.get(pk=kwargs['pk'])
        self.object.delete()
        return redirect('watch:work_list')