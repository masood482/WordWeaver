from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Language(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    native_name = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.name} ({self.code})"

class Genre(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name

class Story(models.Model):
    DIFFICULTY_LEVELS = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100, blank=True)
    synopsis = models.TextField()
    original_language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name='stories')
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    difficulty_level = models.CharField(max_length=20, choices=DIFFICULTY_LEVELS, default='beginner')
    cover_image = models.ImageField(upload_to='story_covers/', null=True, blank=True)
    cover_image_url = models.URLField(blank=True, null=True, help_text="External URL for cover image")
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    is_public = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Stories"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_cover_image_display(self):
        """Return cover image URL, preferring uploaded image over URL"""
        if self.cover_image:
            return self.cover_image.url
        return self.cover_image_url

class Chapter(models.Model):
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='chapters')
    chapter_number = models.PositiveIntegerField()
    title = models.CharField(max_length=200)
    original_content = models.TextField()
    word_count = models.PositiveIntegerField(default=0)
    translation_percentage = models.FloatField(
        validators=[MinValueValidator(0.0), MaxValueValidator(1.0)],
        help_text="Percentage of words to translate (0.0 to 1.0)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['chapter_number']
        unique_together = ['story', 'chapter_number']
    
    def __str__(self):
        return f"{self.story.title} - Chapter {self.chapter_number}"
    
    def save(self, *args, **kwargs):
        # Auto-calculate word count
        if self.original_content:
            self.word_count = len(self.original_content.split())
        super().save(*args, **kwargs)

class ProcessedChapter(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name='processed_versions')
    main_language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name='main_processed_chapters')
    learning_languages = models.ManyToManyField(Language, related_name='learning_processed_chapters')
    processed_content = models.JSONField()  # Stores structured content with translations
    audio_files = models.JSONField(default=dict)  # Stores audio file paths/URLs
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['chapter', 'main_language']
    
    def __str__(self):
        return f"Processed {self.chapter} - Main: {self.main_language}"