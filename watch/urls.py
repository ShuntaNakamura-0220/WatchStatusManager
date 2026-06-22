from django.urls import path

from . import views

app_name = 'watch'

urlpatterns = [
    path('works/', views.work_list, name='work_list'),
    path('works/<int:work_id>/', views.work_detail, name='work_detail'),
]