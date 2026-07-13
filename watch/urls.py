from django.urls import path

from . import views

app_name = 'watch'

urlpatterns = [
    path('works/', views.work_list, name='work_list'),
    path('works/external/add/', views.add_external_work, name='add_external_work'),
    path('works/create/', views.WorkCreateView.as_view(), name='create_work'),
    path('works/<int:pk>/edit/', views.WorkUpdateView.as_view(), name='edit_work'),
    path('memos_delete/<int:pk>', views.WorkDeleteView.as_view(), name='delete_work'),
    path('works/<int:work_id>/records/create/', views.WatchRecordCreateView.as_view(), name='create_watch_record'),
    path('records/<int:pk>/delete/', views.WatchRecordDeleteView.as_view(), name='delete_watch_record'),
    path('works/want/', views.want_list, name='want_list'),
    path('works/watching/', views.watching_list, name='watching_list'),
    path('works/watched/', views.watched_list, name='watched_list'),
    path('works/<int:work_id>/', views.work_detail, name='work_detail'),
]