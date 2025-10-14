from django.contrib import admin
from .models import Target, InfoSource

@admin.register(InfoSource)
class InfoSourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'url')
    search_fields = ('name',)

@admin.register(Target)
class TargetAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')
    search_fields = ('name', 'description')
    list_filter = ('created_at',)
    filter_horizontal = ('sources',)