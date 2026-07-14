# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator

from .models import Work, Category, WatchRecord
from .forms import WorkForm, WatchRecordForm
from .services import get_upcoming_movies, get_upcoming_dramas


ALLOWED_WORK_LIST_VIEWS = {
    'watch:work_list',
    'watch:want_list',
    'watch:watching_list',
    'watch:watched_list',
}


def home(request):
    want_count = Work.objects.filter(status='want').count()
    watching_count = Work.objects.filter(status='watching').count()
    watched_count = Work.objects.filter(status='watched').count()
    recent_works = Work.objects.order_by('-id')[:3]

    upcoming_movies = get_upcoming_movies(limit=20)
    upcoming_dramas = get_upcoming_dramas(limit=20)

    added_movie_titles = set(
        Work.objects.filter(
            category__name='Movie'
        ).values_list(
            'title',
            flat=True
        )
    )

    added_drama_titles = set(
        Work.objects.filter(
            category__name='Drama'
        ).values_list(
            'title',
            flat=True
        )
    )

    context = {
        'want_count': want_count,
        'watching_count': watching_count,
        'watched_count': watched_count,
        'recent_works': recent_works,
        'upcoming_movies': upcoming_movies,
        'upcoming_dramas': upcoming_dramas,
        'added_movie_titles': added_movie_titles,
        'added_drama_titles': added_drama_titles,
    }

    return render(request, 'home.html', context)


@require_POST
def add_external_work(request):
    title = request.POST.get('title', '').strip()
    category_name = request.POST.get('category', '').strip()

    allowed_categories = {
        'Movie',
        'Anime',
        'Drama',
    }

    if not title:
        return redirect('home')

    if category_name not in allowed_categories:
        return redirect('home')

    category = get_object_or_404(
        Category,
        name=category_name,
    )

    Work.objects.get_or_create(
        title=title,
        category=category,
        defaults={
            'status': 'want',
            'rating': None,
        },
    )

    return redirect('home')


def get_work_list_context(request, works, page_title, return_view_name):
    query = request.GET.get('query', '')
    status = request.GET.get('status', '')
    category = request.GET.get('category', '')

    if query:
        works = works.filter(title__icontains=query)

    if status:
        works = works.filter(status=status)

    if category:
        works = works.filter(category_id=category)

    works = works.order_by('id')

    categories = Category.objects.all()

    for category_obj in categories:
        category_obj.id_str = str(category_obj.id)

    paginator = Paginator(works, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return {
        'works': page_obj,
        'page_obj': page_obj,
        'page_title': page_title,
        'categories': categories,
        'query': query,
        'selected_status': status,
        'selected_category': category,
        'return_view_name': return_view_name,
    }


def work_list(request):
    context = get_work_list_context(
        request,
        Work.objects.all(),
        'All Works',
        'watch:work_list'
    )

    return render(request, 'watch/work_list.html', context)


def want_list(request):
    context = get_work_list_context(
        request,
        Work.objects.filter(status='want'),
        'Want to Watch',
        'watch:want_list'
    )

    return render(request, 'watch/work_list.html', context)


def watching_list(request):
    context = get_work_list_context(
        request,
        Work.objects.filter(status='watching'),
        'Watching',
        'watch:watching_list'
    )

    return render(request, 'watch/work_list.html', context)


def watched_list(request):
    context = get_work_list_context(
        request,
        Work.objects.filter(status='watched'),
        'Watched',
        'watch:watched_list'
    )

    return render(request, 'watch/work_list.html', context)


def work_detail(request, work_id):
    work = get_object_or_404(Work, id=work_id)
    watch_records = work.watchrecord_set.all()

    return_view_name = request.GET.get(
        'next',
        'watch:work_list',
    )

    if return_view_name not in ALLOWED_WORK_LIST_VIEWS:
        return_view_name = 'watch:work_list'

    context = {
        'work': work,
        'watch_records': watch_records,
        'return_view_name': return_view_name,
        'return_url': reverse_lazy(return_view_name),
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
    template_name = 'watch/confirm_delete.html'

    def get_return_view_name(self):
        return_view_name = (
            self.request.POST.get('next')
            or self.request.GET.get('next')
        )

        if return_view_name in ALLOWED_WORK_LIST_VIEWS:
            return return_view_name

        return 'watch:work_list'

    def get_success_url(self):
        return reverse_lazy(self.get_return_view_name())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return_view_name = self.get_return_view_name()
        context['page_title'] = 'Delete Work'
        context['message'] = ('Are you sure you want to delete this work?')
        context['target_name'] = self.object.title
        context['cancel_url'] = reverse_lazy(return_view_name)
        context['next'] = return_view_name

        return context



class WatchRecordCreateView(generic.CreateView):
    model = WatchRecord
    form_class = WatchRecordForm
    template_name = 'watch/watch_record_form.html'

    def form_valid(self, form):
        work = get_object_or_404(Work, pk=self.kwargs['work_id'])
        self.object = form.save(commit=False)
        self.object.work = work
        self.object.save()

        return redirect('watch:work_detail', work_id=work.id)


class WatchRecordDeleteView(generic.DeleteView):
    model = WatchRecord
    template_name = 'watch/confirm_delete.html'

    def get_success_url(self):
        return reverse_lazy('watch:work_detail', kwargs={'work_id': self.object.work.id})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Delete Watch Record'
        context['message'] = 'Are you sure you want to delete this watch record?'
        context['target_name'] = (self.object.work.title + ' - ' + self.object.watched_date.strftime('%Y/%m/%d'))
        context['cancel_url'] = reverse_lazy('watch:work_detail', kwargs={'work_id': self.object.work.id})
        return context