import re
import spacy
from typing import List, Dict
from apps.stories.models import Language
from .translation_service import translation_service, transliteration_service

class EnhancedLanguageProcessor:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")
        self.translation_cache = {}
        self.transliteration_cache = {}
    
    def extract_words_by_frequency_and_pos(self, text: str, percentage: float) -> List[Dict]:
        """
        Extract words based on frequency and part-of-speech tags using spaCy.
        Prioritizes content words (nouns, verbs, adjectives, adverbs) over function words.
        """
        doc = self.nlp(text)
        
        # Count word frequencies
        word_freq = {}
        for token in doc:
            if token.is_alpha and not token.is_stop and len(token.text) > 2:
                lemma = token.lemma_.lower()
                if lemma in word_freq:
                    word_freq[lemma]['count'] += 1
                    word_freq[lemma]['tokens'].append(token)
                else:
                    word_freq[lemma] = {
                        'count': 1,
                        'tokens': [token],
                        'pos': token.pos_,
                        'lemma': lemma
                    }
        
        # Sort by frequency (descending)
        sorted_words = sorted(word_freq.values(), key=lambda x: x['count'], reverse=True)
        
        # Classify words by importance
        content_words = []  # Nouns, verbs, adjectives, adverbs
        function_words = []  # Other parts of speech
        
        for word_info in sorted_words:
            if word_info['pos'] in ['NOUN', 'VERB', 'ADJ', 'ADV']:
                content_words.append(word_info)
            else:
                function_words.append(word_info)
        
        # Calculate how many words to select based on percentage
        total_content_words = len(content_words)
        total_function_words = len(function_words)
        
        # Higher percentage means more words, including function words
        if percentage <= 0.3:
            # Beginner: Only high-frequency content words
            num_words = max(1, int(total_content_words * percentage * 2))
            selected_words = content_words[:num_words]
        elif percentage <= 0.7:
            # Intermediate: Mix of content and some function words
            content_count = int(total_content_words * percentage)
            function_count = int(total_function_words * (percentage - 0.3) * 2)
            selected_words = content_words[:content_count] + function_words[:function_count]
        else:
            # Advanced: Most content words and many function words
            content_count = int(total_content_words * 0.8)
            function_count = int(total_function_words * (percentage - 0.5))
            selected_words = content_words[:content_count] + function_words[:function_count]
        
        # Convert to token-based selection
        selected_tokens = []
        for word_info in selected_words:
            selected_tokens.extend(word_info['tokens'])
        
        return selected_tokens
    
    def translate_word(self, word: str, source_lang: str, target_lang: str) -> str:
        """Translate word using translation service with caching"""
        cache_key = f"{source_lang}_{target_lang}_{word}"
        
        if cache_key in self.translation_cache:
            return self.translation_cache[cache_key]
        
        try:
            translated_word = translation_service.translate_text(word, source_lang, target_lang)
            
            # Clean up the translation
            if source_lang == 'en' and target_lang in ['es', 'fr', 'it', 'de', 'pt']:
                # Remove definite articles that might be added
                translated_word = re.sub(r'^(el |la |los |las |le |les |der |die |das |il |lo |l\'|o |a |os |as )', '', translated_word, flags=re.IGNORECASE)
            
            self.translation_cache[cache_key] = translated_word
            return translated_word
        except Exception as e:
            print(f"Translation error for {word}: {e}")
            return word  # Fallback to original word
    
    def transliterate_word(self, word: str, language_code: str, original_word: str = "") -> str:
        """Transliterate word using transliteration service with caching"""
        cache_key = f"{language_code}_{word}"
        
        if cache_key in self.transliteration_cache:
            return self.transliteration_cache[cache_key]
        
        try:
            transliterated = transliteration_service.transliterate_text(word, language_code, original_word)
            self.transliteration_cache[cache_key] = transliterated
            return transliterated
        except Exception as e:
            print(f"Transliteration error for {word}: {e}")
            return word.lower()
    
    def process_text(self, text: str, main_language: Language, learning_languages: List[Language], translation_percentage: float) -> Dict:
        """
        Process text with enhanced word selection and proper formatting:
        [translated_word]{original_word}transliteration
        """
        # Extract words to translate based on content and frequency
        tokens_to_translate = self.extract_words_by_frequency_and_pos(text, translation_percentage)
        
        # Create a set of token indices that should be translated
        translate_indices = {token.i for token in tokens_to_translate}
        
        # Process the text with spaCy
        doc = self.nlp(text)
        
        processed_words = []
        translations = {}
        audio_files = {}
        
        for token in doc:
            word = token.text
            
            if token.i in translate_indices and learning_languages:
                # This word should be translated
                translation_data = {}
                
                for lang in learning_languages:
                    try:
                        # Translate the word
                        translated_word = self.translate_word(word, main_language.code, lang.code)
                        
                        # Transliterate the translated word
                        transliteration = self.transliterate_word(translated_word, lang.code, word)
                        
                        translation_data[lang.code] = {
                            'translated': translated_word,
                            'transliteration': transliteration,
                            'audio_key': f"{word}_{lang.code}_{token.i}"
                        }
                        
                        # Mock audio file path
                        audio_files[translation_data[lang.code]['audio_key']] = f"/media/audio/{word}_{lang.code}.mp3"
                        
                    except Exception as e:
                        print(f"Error processing word '{word}' for {lang.code}: {e}")
                        # Fallback: use the original word
                        translation_data[lang.code] = {
                            'translated': word,
                            'transliteration': word.lower(),
                            'audio_key': f"{word}_{lang.code}_{token.i}"
                        }
                
                # Create the formatted word: [translated]{original}transliteration
                formatted_word = f"[{translation_data[learning_languages[0].code]['translated']}]{{{word}}}{translation_data[learning_languages[0].code]['transliteration']}"
                
                processed_word = {
                    'original': word,
                    'formatted': formatted_word,
                    'translations': translation_data,
                    'is_translated': True,
                    'pos': token.pos_
                }
                
                translations[f"word_{token.i}"] = {
                    'original': word,
                    'formatted': formatted_word,
                    'translations': translation_data,
                    'pos': token.pos_
                }
                
            else:
                processed_word = {
                    'original': word,
                    'formatted': word,  # Keep original for non-translated words
                    'translations': {},
                    'is_translated': False,
                    'pos': token.pos_
                }
            
            processed_words.append(processed_word)
        
        # Reconstruct the processed text with the exact format
        processed_text = self.reconstruct_text(processed_words, doc)
        
        return {
            'processed_words': processed_words,
            'processed_text': processed_text,
            'translations': translations,
            'audio_files': audio_files,
            'metadata': {
                'main_language': main_language.code,
                'learning_languages': [lang.code for lang in learning_languages],
                'translation_percentage': translation_percentage,
                'total_words': len([token for token in doc if token.is_alpha]),
                'translated_words': len(translate_indices),
                'content_analysis': {
                    'nouns_translated': len([t for t in tokens_to_translate if t.pos_ == 'NOUN']),
                    'verbs_translated': len([t for t in tokens_to_translate if t.pos_ == 'VERB']),
                    'adjectives_translated': len([t for t in tokens_to_translate if t.pos_ == 'ADJ']),
                    'adverbs_translated': len([t for t in tokens_to_translate if t.pos_ == 'ADV']),
                }
            }
        }
    
    def reconstruct_text(self, processed_words: List[Dict], original_doc) -> str:
        """Reconstruct the text from processed words while preserving original spacing and punctuation"""
        reconstructed = []
        
        for i, word_obj in enumerate(processed_words):
            if i < len(original_doc):
                # Preserve original whitespace
                if i > 0:
                    # Add the whitespace that was after the previous token
                    reconstructed.append(original_doc[i-1].whitespace_)
                
                # Add the formatted word
                reconstructed.append(word_obj['formatted'])
        
        # Add trailing whitespace from the last token
        if processed_words and len(original_doc) > 0:
            reconstructed.append(original_doc[-1].whitespace_)
        
        return ''.join(reconstructed)

# Global instance
language_processor = EnhancedLanguageProcessor()