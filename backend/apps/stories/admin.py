from django.contrib import admin
from .models import Language, Genre, Tag, Story, Chapter, ProcessedChapter

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'native_name']
    search_fields = ['name', 'code']
    list_filter = ['code']

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

class ChapterInline(admin.TabularInline):
    model = Chapter
    extra = 1
    fields = ['chapter_number', 'title', 'word_count', 'translation_percentage']
    readonly_fields = ['word_count']

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'original_language', 'genre', 'difficulty_level', 'is_public', 'created_at', 'cover_image_display']
    list_filter = ['genre', 'difficulty_level', 'is_public', 'created_at']
    search_fields = ['title', 'author', 'synopsis']
    filter_horizontal = ['tags']
    inlines = [ChapterInline]
    readonly_fields = ['created_at', 'updated_at', 'cover_image_display']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'author', 'synopsis', 'original_language', 'genre', 'tags')
        }),
        ('Story Details', {
            'fields': ('difficulty_level', 'cover_image', 'cover_image_url')
        }),
        ('Visibility', {
            'fields': ('is_public', 'uploaded_by')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'cover_image_display'),
            'classes': ('collapse',)
        }),
    )
    
    def cover_image_display(self, obj):
        return obj.get_cover_image_display()
    cover_image_display.short_description = 'Cover Image Display'

@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ['story', 'chapter_number', 'title', 'word_count', 'translation_percentage', 'created_at']
    list_filter = ['story', 'created_at']
    search_fields = ['title', 'original_content']
    readonly_fields = ['word_count', 'created_at', 'updated_at']
    
    fieldsets = (
        (None, {
            'fields': ('story', 'chapter_number', 'title')
        }),
        ('Content', {
            'fields': ('original_content', 'word_count', 'translation_percentage')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        # Auto-calculate word count if content changes
        if 'original_content' in form.changed_data or not obj.word_count:
            obj.word_count = len(obj.original_content.split())
        super().save_model(request, obj, form, change)

@admin.register(ProcessedChapter)
class ProcessedChapterAdmin(admin.ModelAdmin):
    list_display = ['chapter', 'main_language', 'created_at']
    list_filter = ['main_language', 'created_at']
    filter_horizontal = ['learning_languages']
    readonly_fields = ['created_at']