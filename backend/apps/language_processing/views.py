from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from apps.stories.models import Chapter, ProcessedChapter, Language
from apps.stories.serializers import ProcessedChapterSerializer
from .utils import language_processor

@method_decorator(csrf_exempt, name='dispatch')
class LanguageProcessingViewSet(viewsets.ViewSet):
    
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
            
            # Process the content with enhanced processor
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
            import traceback
            error_details = traceback.format_exc()
            print(f"Processing error: {error_details}")
            return Response(
                {'error': f'Processing failed: {str(e)}', 'details': error_details}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )