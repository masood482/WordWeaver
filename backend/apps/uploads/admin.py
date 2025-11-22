from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import UploadedFile

@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'file_type', 'processed', 'uploaded_at']
    list_filter = ['file_type', 'processed', 'uploaded_at']
    search_fields = ['title', 'user__username']
    readonly_fields = ['uploaded_at']