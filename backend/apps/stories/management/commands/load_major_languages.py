from django.core.management.base import BaseCommand
from apps.stories.models import Language, Genre, Tag

class Command(BaseCommand):
    help = 'Load major languages, genres, and tags into the database'

    def handle(self, *args, **options):
        self.stdout.write('Loading major languages, genres, and tags...')
        
        # Major languages of the world (expanded list)
        major_languages = [
            # Original languages
            {'code': 'en', 'name': 'English', 'native_name': 'English'},
            {'code': 'es', 'name': 'Spanish', 'native_name': 'Español'},
            {'code': 'fr', 'name': 'French', 'native_name': 'Français'},
            {'code': 'de', 'name': 'German', 'native_name': 'Deutsch'},
            {'code': 'it', 'name': 'Italian', 'native_name': 'Italiano'},
            {'code': 'pt', 'name': 'Portuguese', 'native_name': 'Português'},
            {'code': 'ru', 'name': 'Russian', 'native_name': 'Русский'},
            {'code': 'zh', 'name': 'Chinese', 'native_name': '中文'},
            {'code': 'ja', 'name': 'Japanese', 'native_name': '日本語'},
            {'code': 'ko', 'name': 'Korean', 'native_name': '한국어'},
            {'code': 'ar', 'name': 'Arabic', 'native_name': 'العربية'},
            {'code': 'hi', 'name': 'Hindi', 'native_name': 'हिन्दी'},
            {'code': 'bn', 'name': 'Bengali', 'native_name': 'বাংলা'},
            {'code': 'pa', 'name': 'Punjabi', 'native_name': 'ਪੰਜਾਬੀ'},
            {'code': 'jw', 'name': 'Javanese', 'native_name': 'Basa Jawa'},
            {'code': 'ms', 'name': 'Malay', 'native_name': 'Bahasa Melayu'},
            {'code': 'te', 'name': 'Telugu', 'native_name': 'తెలుగు'},
            {'code': 'vi', 'name': 'Vietnamese', 'native_name': 'Tiếng Việt'},
            {'code': 'tr', 'name': 'Turkish', 'native_name': 'Türkçe'},
            {'code': 'fa', 'name': 'Persian', 'native_name': 'فارسی'},
            {'code': 'ur', 'name': 'Urdu', 'native_name': 'اردو'},
            {'code': 'pl', 'name': 'Polish', 'native_name': 'Polski'},
            {'code': 'uk', 'name': 'Ukrainian', 'native_name': 'Українська'},
            {'code': 'nl', 'name': 'Dutch', 'native_name': 'Nederlands'},
            {'code': 'el', 'name': 'Greek', 'native_name': 'Ελληνικά'},
            {'code': 'he', 'name': 'Hebrew', 'native_name': 'עברית'},
            {'code': 'th', 'name': 'Thai', 'native_name': 'ไทย'},
            {'code': 'sv', 'name': 'Swedish', 'native_name': 'Svenska'},
            {'code': 'cs', 'name': 'Czech', 'native_name': 'Čeština'},
            {'code': 'ro', 'name': 'Romanian', 'native_name': 'Română'},
            {'code': 'hu', 'name': 'Hungarian', 'native_name': 'Magyar'},
            {'code': 'da', 'name': 'Danish', 'native_name': 'Dansk'},
            {'code': 'fi', 'name': 'Finnish', 'native_name': 'Suomi'},
            {'code': 'sk', 'name': 'Slovak', 'native_name': 'Slovenčina'},
            {'code': 'no', 'name': 'Norwegian', 'native_name': 'Norsk'},
            {'code': 'bg', 'name': 'Bulgarian', 'native_name': 'Български'},
            {'code': 'hr', 'name': 'Croatian', 'native_name': 'Hrvatski'},
            {'code': 'sr', 'name': 'Serbian', 'native_name': 'Српски'},
            {'code': 'id', 'name': 'Indonesian', 'native_name': 'Bahasa Indonesia'},
            {'code': 'fil', 'name': 'Filipino', 'native_name': 'Filipino'},
            
            # New languages from your list
            {'code': 'ht', 'name': 'Haitian Creole', 'native_name': 'Kreyòl ayisyen'},
            {'code': 'ta', 'name': 'Tamil', 'native_name': 'தமிழ்'},
            {'code': 'te', 'name': 'Telugu', 'native_name': 'తెలుగు'},
            {'code': 'hr', 'name': 'Croatian', 'native_name': 'Hrvatski'},
            {'code': 'hu', 'name': 'Hungarian', 'native_name': 'Magyar'},
            {'code': 'th', 'name': 'Thai', 'native_name': 'ไทย'},
            {'code': 'kn', 'name': 'Kannada', 'native_name': 'ಕನ್ನಡ'},
            {'code': 'tl', 'name': 'Tagalog', 'native_name': 'Tagalog'},
            {'code': 'hy', 'name': 'Armenian', 'native_name': 'Հայերեն'},
            {'code': 'he', 'name': 'Hebrew', 'native_name': 'עברית'},
            {'code': 'tr', 'name': 'Turkish', 'native_name': 'Türkçe'},
            {'code': 'pt', 'name': 'Portuguese', 'native_name': 'Português'},
            {'code': 'be', 'name': 'Belarusian', 'native_name': 'Беларуская'},
            {'code': 'nn', 'name': 'Norwegian Nynorsk', 'native_name': 'Norsk nynorsk'},
            {'code': 'no', 'name': 'Norwegian', 'native_name': 'Norsk'},
            {'code': 'nl', 'name': 'Dutch', 'native_name': 'Nederlands'},
            {'code': 'ja', 'name': 'Japanese', 'native_name': '日本語'},
            {'code': 'sq', 'name': 'Albanian', 'native_name': 'Shqip'},
            {'code': 'bg', 'name': 'Bulgarian', 'native_name': 'Български'},
            {'code': 'sr', 'name': 'Serbian', 'native_name': 'Српски'},
            {'code': 'sw', 'name': 'Swahili', 'native_name': 'Kiswahili'},
            {'code': 'sv', 'name': 'Swedish', 'native_name': 'Svenska'},
            {'code': 'fr', 'name': 'French', 'native_name': 'Français'},
            {'code': 'la', 'name': 'Latin', 'native_name': 'Latina'},
            {'code': 'cs', 'name': 'Czech', 'native_name': 'Čeština'},
            {'code': 'yi', 'name': 'Yiddish', 'native_name': 'ייִדיש'},
            {'code': 'hi', 'name': 'Hindi', 'native_name': 'हिन्दी'},
            {'code': 'da', 'name': 'Danish', 'native_name': 'Dansk'},
            {'code': 'fi', 'name': 'Finnish', 'native_name': 'Suomi'},
            {'code': 'de', 'name': 'German', 'native_name': 'Deutsch'},
            {'code': 'sh', 'name': 'Serbo-Croatian', 'native_name': 'Srpskohrvatski'},
            {'code': 'sk', 'name': 'Slovak', 'native_name': 'Slovenčina'},
            {'code': 'fa', 'name': 'Persian', 'native_name': 'فارسی'},
            {'code': 'lt', 'name': 'Lithuanian', 'native_name': 'Lietuvių'},
            {'code': 'sl', 'name': 'Slovene', 'native_name': 'Slovenščina'},
            {'code': 'lv', 'name': 'Latvian', 'native_name': 'Latviešu'},
            {'code': 'bs', 'name': 'Bosnian', 'native_name': 'Bosanski'},
            {'code': 'gu', 'name': 'Gujarati', 'native_name': 'ગુજરાતી'},
            {'code': 'it', 'name': 'Italian', 'native_name': 'Italiano'},
            {'code': 'is', 'name': 'Icelandic', 'native_name': 'Íslenska'},
            {'code': 'es', 'name': 'Spanish', 'native_name': 'Español'},
            {'code': 'uk', 'name': 'Ukrainian', 'native_name': 'Українська'},
            {'code': 'ka', 'name': 'Georgian', 'native_name': 'ქართული'},
            {'code': 'ur', 'name': 'Urdu', 'native_name': 'اردو'},
            {'code': 'id', 'name': 'Indonesian', 'native_name': 'Bahasa Indonesia'},
            {'code': 'mr', 'name': 'Marathi', 'native_name': 'मराठी'},
            {'code': 'ko', 'name': 'Korean', 'native_name': '한국어'},
            {'code': 'gl', 'name': 'Galician', 'native_name': 'Galego'},
            {'code': 'km', 'name': 'Khmer', 'native_name': 'ភាសាខ្មែរ'},
            {'code': 'ca', 'name': 'Catalan', 'native_name': 'Català'},
            {'code': 'ro', 'name': 'Romanian', 'native_name': 'Română'},
            {'code': 'eu', 'name': 'Basque', 'native_name': 'Euskara'},
            {'code': 'mk', 'name': 'Macedonian', 'native_name': 'Македонски'},
            {'code': 'ru', 'name': 'Russian', 'native_name': 'Русский'},
            {'code': 'az', 'name': 'Azerbaijani', 'native_name': 'Azərbaycanca'},
            {'code': 'zh', 'name': 'Chinese', 'native_name': '中文'},
            {'code': 'et', 'name': 'Estonian', 'native_name': 'Eesti'},
            {'code': 'cy', 'name': 'Welsh', 'native_name': 'Cymraeg'},
            {'code': 'ar', 'name': 'Arabic', 'native_name': 'العربية'},
            {'code': 'bn', 'name': 'Bengali', 'native_name': 'বাংলা'},
            {'code': 'am', 'name': 'Amharic', 'native_name': 'አማርኛ'},
            {'code': 'ga', 'name': 'Irish', 'native_name': 'Gaeilge'},
            {'code': 'ms', 'name': 'Malay', 'native_name': 'Bahasa Melayu'},
            {'code': 'af', 'name': 'Afrikaans', 'native_name': 'Afrikaans'},
            {'code': 'pl', 'name': 'Polish', 'native_name': 'Polski'},
            {'code': 'el', 'name': 'Greek', 'native_name': 'Ελληνικά'},
            {'code': 'eo', 'name': 'Esperanto', 'native_name': 'Esperanto'},
            {'code': 'mt', 'name': 'Maltese', 'native_name': 'Malti'},
        ]
        
        # Remove duplicates by code
        seen_codes = set()
        unique_languages = []
        for lang in major_languages:
            if lang['code'] not in seen_codes:
                seen_codes.add(lang['code'])
                unique_languages.append(lang)
        
        for lang_data in unique_languages:
            lang, created = Language.objects.get_or_create(
                code=lang_data['code'],
                defaults=lang_data
            )
            if created:
                self.stdout.write(f'Created language: {lang.name}')
        
        # Common genres
        genres = [
            {'name': 'Fantasy', 'description': 'Imaginary worlds, magic, and mythical creatures'},
            {'name': 'Science Fiction', 'description': 'Futuristic technology, space, and scientific concepts'},
            {'name': 'Mystery', 'description': 'Crime solving, puzzles, and suspense'},
            {'name': 'Romance', 'description': 'Love stories and relationships'},
            {'name': 'Adventure', 'description': 'Exciting journeys and dangerous quests'},
            {'name': 'Horror', 'description': 'Scary stories and supernatural elements'},
            {'name': 'Historical Fiction', 'description': 'Stories set in historical periods'},
            {'name': 'Contemporary', 'description': 'Modern day stories and issues'},
            {'name': 'Classic', 'description': 'Timeless literary works'},
            {'name': 'Children', 'description': 'Stories for young readers'},
            {'name': 'Young Adult', 'description': 'Stories for teenage readers'},
            {'name': 'Biography', 'description': 'Real life stories of people'},
            {'name': 'Self-Help', 'description': 'Personal development and improvement'},
            {'name': 'Educational', 'description': 'Learning-focused content'},
            {'name': 'Comedy', 'description': 'Humorous and funny stories'},
            {'name': 'Drama', 'description': 'Emotional and serious stories'},
            {'name': 'Thriller', 'description': 'Suspenseful and exciting stories'},
            {'name': 'Poetry', 'description': 'Verse and poetic works'},
            {'name': 'Folklore', 'description': 'Traditional stories and myths'},
            {'name': 'Travel', 'description': 'Stories about places and journeys'},
        ]
        
        # Create genres
        for genre_data in genres:
            genre, created = Genre.objects.get_or_create(
                name=genre_data['name'],
                defaults={'description': genre_data['description']}
            )
            if created:
                self.stdout.write(f'Created genre: {genre.name}')
        
        # Common tags
        tags = [
            'Beginner', 'Intermediate', 'Advanced', 'Short', 'Long', 'Classic',
            'Modern', 'Award-Winning', 'Popular', 'New', 'Bestseller', 'Series',
            'Standalone', 'Illustrated', 'Audio Available', 'Quick Read',
            'Vocabulary Builder', 'Grammar Focus', 'Conversational', 'Business',
            'Academic', 'Casual', 'Formal', 'Slang', 'Cultural', 'Historical',
            'Contemporary', 'Urban', 'Rural', 'Family', 'Friendship', 'Career',
            'Travel', 'Food', 'Health', 'Technology', 'Nature', 'Animals',
            'Science', 'Art', 'Music', 'Sports', 'Action', 'Thoughtful',
            'Emotional', 'Funny', 'Serious', 'Light', 'Dark', 'Hopeful'
        ]
        
        # Create tags
        for tag_name in tags:
            tag, created = Tag.objects.get_or_create(name=tag_name)
            if created:
                self.stdout.write(f'Created tag: {tag.name}')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully loaded major languages, genres, and tags!')
        )