from django.contrib import admin

# Register your models here.
from .models import Category, Work, WatchRecord


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Work)
class WorkAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'category',
        'status',
        'rating',
    )

    list_filter = (
        'category',
        'status',
    )

    search_fields = (
        'title',
    )

    ordering = (
        'id',
    )


@admin.register(WatchRecord)
class WatchRecordAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'work',
        'watched_date',
    )

    list_filter = (
        'watched_date',
    )

    search_fields = (
        'work__title',
    )

    ordering = (
        '-watched_date',
    )