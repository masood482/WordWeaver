from rest_framework import serializers
from .models import Language, Genre, Tag, Story, Chapter, ProcessedChapter

class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = ['id', 'code', 'name', 'native_name']

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name', 'description']

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class StoryListSerializer(serializers.ModelSerializer):
    genre = GenreSerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    original_language = LanguageSerializer(read_only=True)
    cover_image_display = serializers.SerializerMethodField()
    
    class Meta:
        model = Story
        fields = [
            'id', 'title', 'author', 'synopsis', 'genre', 'tags',
            'original_language', 'difficulty_level', 'cover_image',
            'cover_image_url', 'cover_image_display', 'created_at'
        ]
    
    def get_cover_image_display(self, obj):
        return obj.get_cover_image_display()

class ChapterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chapter
        fields = [
            'id', 'chapter_number', 'title', 'original_content',
            'word_count', 'translation_percentage', 'created_at'
        ]

class StoryDetailSerializer(serializers.ModelSerializer):
    genre = GenreSerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    original_language = LanguageSerializer(read_only=True)
    chapters = ChapterSerializer(many=True, read_only=True)
    cover_image_display = serializers.SerializerMethodField()
    
    class Meta:
        model = Story
        fields = [
            'id', 'title', 'author', 'synopsis', 'genre', 'tags',
            'original_language', 'difficulty_level', 'cover_image',
            'cover_image_url', 'cover_image_display', 'chapters', 
            'created_at', 'updated_at'
        ]
    
    def get_cover_image_display(self, obj):
        return obj.get_cover_image_display()

class ProcessedChapterSerializer(serializers.ModelSerializer):
    chapter = ChapterSerializer(read_only=True)
    main_language = LanguageSerializer(read_only=True)
    learning_languages = LanguageSerializer(many=True, read_only=True)
    
    class Meta:
        model = ProcessedChapter
        fields = [
            'id', 'chapter', 'main_language', 'learning_languages',
            'processed_content', 'audio_files', 'created_at'
        ]