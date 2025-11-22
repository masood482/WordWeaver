import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from apps.stories.models import Language, Genre, Tag, Story, Chapter

class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Starting to populate sample data...')
        
        # Create languages
        languages_data = [
            {'code': 'en', 'name': 'English', 'native_name': 'English'},
            {'code': 'es', 'name': 'Spanish', 'native_name': 'Español'},
            {'code': 'fr', 'name': 'French', 'native_name': 'Français'},
            {'code': 'de', 'name': 'German', 'native_name': 'Deutsch'},
            {'code': 'ru', 'name': 'Russian', 'native_name': 'Русский'},
            {'code': 'ja', 'name': 'Japanese', 'native_name': '日本語'},
        ]
        
        for lang_data in languages_data:
            lang, created = Language.objects.get_or_create(
                code=lang_data['code'],
                defaults=lang_data
            )
            if created:
                self.stdout.write(f'Created language: {lang.name}')
        
        # Create genres
        genres_data = ['Fantasy', 'Science Fiction', 'Mystery', 'Romance', 'Adventure']
        for genre_name in genres_data:
            genre, created = Genre.objects.get_or_create(name=genre_name)
            if created:
                self.stdout.write(f'Created genre: {genre.name}')
        
        # Create tags
        tags_data = ['Beginner', 'Intermediate', 'Advanced', 'Short', 'Long', 'Classic']
        for tag_name in tags_data:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            if created:
                self.stdout.write(f'Created tag: {tag.name}')
        
        # Create a sample user
        user, created = User.objects.get_or_create(
            username='sample_user',
            defaults={
                'email': 'sample@wordweaver.com',
                'is_staff': True,
                'is_superuser': True
            }
        )
        
        if created:
            user.set_password('password123')
            user.save()
            self.stdout.write('Created sample user')
        
        # Get the English language
        english = Language.objects.get(code='en')
        adventure_genre = Genre.objects.get(name='Adventure')
        
        # Create sample story
        story_data = {
            'title': 'The Mysterious Island',
            'author': 'Jules Verne',
            'synopsis': 'A group of men escape captivity in a balloon and end up on a mysterious island in the Pacific. They must use their skills to survive and uncover the island\'s secrets.',
            'original_language': english,
            'genre': adventure_genre,
            'difficulty_level': 'intermediate',
            'uploaded_by': user,
            'is_public': True
        }
        
        story, created = Story.objects.get_or_create(
            title=story_data['title'],
            defaults=story_data
        )
        
        if created:
            # Add tags
            beginner_tag = Tag.objects.get(name='Beginner')
            adventure_tag = Tag.objects.get(name='Adventure')
            story.tags.add(beginner_tag, adventure_tag)
            
            # Create chapters
            chapters_data = [
                {
                    'chapter_number': 1,
                    'title': 'The Storm',
                    'content': 'The sea was raging, and the wind howled like a pack of wolves. Five men clung to the remains of their balloon, hoping against hope that they would survive the storm. Cyrus Smith, the engineer, calculated their position as best he could, but the instruments were lost in the chaos. The balloon was descending rapidly, and land was nowhere in sight.',
                    'percentage': 0.05
                },
                {
                    'chapter_number': 2,
                    'title': 'Land Ahoy!',
                    'content': 'As the sun rose, the storm began to subside. In the distance, they spotted land - an island that was not on any of their maps. Hope surged in their hearts as they guided what was left of their balloon toward the unknown shore. The island appeared lush and green, with tall mountains in the center and beaches along the coast.',
                    'percentage': 0.15
                },
                {
                    'chapter_number': 3,
                    'title': 'First Steps',
                    'content': 'They landed roughly on the beach, exhausted but alive. As they took their first steps on the island, they realized they had no supplies, no tools, and no way to call for help. But they had each other, and they had their skills. Cyrus Smith immediately began assessing their situation and planning their survival.',
                    'percentage': 0.25
                }
            ]
            
            for chapter_data in chapters_data:
                Chapter.objects.create(
                    story=story,
                    chapter_number=chapter_data['chapter_number'],
                    title=chapter_data['title'],
                    original_content=chapter_data['content'],
                    word_count=len(chapter_data['content'].split()),
                    translation_percentage=chapter_data['percentage']
                )
            
            self.stdout.write(f'Created story: {story.title} with {len(chapters_data)} chapters')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully populated sample data')
        )