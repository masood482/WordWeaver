from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Story, Chapter, ProcessedChapter, Language, Genre, Tag
from .serializers import (
    StoryListSerializer, StoryDetailSerializer, ChapterSerializer,
    ProcessedChapterSerializer, LanguageSerializer, GenreSerializer, TagSerializer
)
from apps.language_processing.utils import language_processor

class LanguageViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer

class GenreViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

class TagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

class StoryViewSet(viewsets.ModelViewSet):
    queryset = Story.objects.filter(is_public=True)
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return StoryDetailSerializer
        return StoryListSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by genre
        genre = self.request.query_params.get('genre')
        if genre:
            queryset = queryset.filter(genre__name=genre)
        
        # Filter by language
        language = self.request.query_params.get('language')
        if language:
            queryset = queryset.filter(original_language__code=language)
        
        # Filter by difficulty
        difficulty = self.request.query_params.get('difficulty')
        if difficulty:
            queryset = queryset.filter(difficulty_level=difficulty)
        
        # Search by title or author
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) | 
                Q(author__icontains=search)
            )
        
        return queryset
    
    @action(detail=True, methods=['get'])
    def chapters(self, request, pk=None):
        story = self.get_object()
        chapters = story.chapters.all()
        serializer = ChapterSerializer(chapters, many=True)
        return Response(serializer.data)

class ChapterViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Chapter.objects.all()
    serializer_class = ChapterSerializer

class ProcessedChapterViewSet(viewsets.ModelViewSet):
    queryset = ProcessedChapter.objects.all()
    serializer_class = ProcessedChapterSerializer
    
    @action(detail=False, methods=['post'])
    def process_chapter(self, request):
        chapter_id = request.data.get('chapter_id')
        main_language_id = request.data.get('main_language_id')
        learning_language_ids = request.data.get('learning_language_ids', [])
        
        try:
            chapter = Chapter.objects.get(id=chapter_id)
            main_language = Language.objects.get(id=main_language_id)
            learning_languages = Language.objects.filter(id__in=learning_language_ids)
            
            if not learning_languages:
                return Response(
                    {'error': 'No learning languages selected'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Process the content using our language processor
            processed_content = language_processor.process_text(
                chapter.original_content,
                main_language,
                learning_languages,
                chapter.translation_percentage
            )
            
            # Create or update processed chapter
            processed_chapter, created = ProcessedChapter.objects.get_or_create(
                chapter=chapter,
                main_language=main_language,
                defaults={
                    'processed_content': processed_content,
                    'audio_files': processed_content.get('audio_files', {})
                }
            )
            
            if not created:
                processed_chapter.processed_content = processed_content
                processed_chapter.audio_files = processed_content.get('audio_files', {})
                processed_chapter.save()
            
            # Set learning languages
            processed_chapter.learning_languages.set(learning_languages)
            
            serializer = ProcessedChapterSerializer(processed_chapter)
            return Response(serializer.data)
            
        except Chapter.DoesNotExist:
            return Response(
                {'error': 'Chapter not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        except Language.DoesNotExist:
            return Response(
                {'error': 'Language not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {'error': f'Processing failed: {str(e)}'}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['get'])
    def get_by_chapter_and_languages(self, request, pk=None):
        """Get processed chapter by chapter ID and languages"""
        chapter_id = request.query_params.get('chapter_id')
        main_language_id = request.query_params.get('main_language_id')
        learning_language_ids = request.query_params.getlist('learning_language_ids[]')
        
        if not chapter_id or not main_language_id:
            return Response(
                {'error': 'chapter_id and main_language_id are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            processed_chapter = ProcessedChapter.objects.get(
                chapter_id=chapter_id,
                main_language_id=main_language_id
            )
            
            # Check if learning languages match
            if learning_language_ids:
                current_learning_languages = set(processed_chapter.learning_languages.values_list('id', flat=True))
                requested_learning_languages = set(map(int, learning_language_ids))
                
                if current_learning_languages != requested_learning_languages:
                    # Languages don't match, need to reprocess
                    return Response(
                        {'error': 'Processed chapter not found for specified languages'},
                        status=status.HTTP_404_NOT_FOUND
                    )
            
            serializer = self.get_serializer(processed_chapter)
            return Response(serializer.data)
            
        except ProcessedChapter.DoesNotExist:
            return Response(
                {'error': 'Processed chapter not found'},
                status=status.HTTP_404_NOT_FOUND
            )