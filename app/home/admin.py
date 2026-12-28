from django.contrib import admin
from .models import Description


@admin.register(Description)
class DescriptionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'short_description',
        'created_at',
    )

    search_fields = (
        'title',
        'short_description',
        'description',
    )

    list_filter = ('created_at',)

    ordering = ('-created_at',)
