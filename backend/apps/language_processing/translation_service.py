import re
import logging
from googletrans import Translator as GoogleTranslator
from deep_translator import GoogleTranslator as DeepGoogleTranslator
from deep_translator import MyMemoryTranslator
import pyarabic.trans as arabic_trans
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
import pinyin
from cn2an import transform

logger = logging.getLogger(__name__)

class TranslationService:
    def __init__(self):
        self.google_translator = GoogleTranslator()
        self.deep_google_translator = DeepGoogleTranslator
        self.my_memory_translator = MyMemoryTranslator
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text with fallback mechanisms"""
        try:
            # Try googletrans first
            translation = self.google_translator.translate(text, src=source_lang, dest=target_lang)
            if translation and translation.text:
                return translation.text
        except Exception as e:
            logger.warning(f"GoogleTrans failed: {e}, trying deep-translator")
        
        try:
            # Try deep-translator Google backend
            translator = self.deep_google_translator(source=source_lang, target=target_lang)
            translation = translator.translate(text)
            if translation:
                return translation
        except Exception as e:
            logger.warning(f"Deep Translator Google failed: {e}, trying MyMemory")
        
        try:
            # Try MyMemory translator as final fallback
            translator = self.my_memory_translator(source=source_lang, target=target_lang)
            translation = translator.translate(text)
            if translation:
                return translation
        except Exception as e:
            logger.warning(f"MyMemory translator failed: {e}")
        
        # Final fallback
        return text

class TransliterationService:
    def __init__(self):
        pass
    
    def transliterate_text(self, text: str, language_code: str, source_text: str = "") -> str:
        """Transliterate text based on language code"""
        try:
            if language_code == 'ar':
                return self._transliterate_arabic(text)
            elif language_code in ['hi', 'bn', 'te', 'ta', 'mr', 'gu', 'kn', 'ml', 'pa', 'or', 'as', 'ks', 'ne', 'sd', 'si', 'ur']:
                return self._transliterate_indic(text, language_code)
            elif language_code == 'zh':
                return self._transliterate_chinese(text)
            elif language_code in ['ru', 'uk', 'bg', 'sr', 'mk']:
                return self._transliterate_cyrillic(text, language_code)
            elif language_code in ['el', 'he', 'ar', 'th', 'ko', 'ja']:
                return self._transliterate_special(text, language_code)
            else:
                # Use uroman-like simple transliteration for other languages
                return self._transliterate_fallback(text)
        except Exception as e:
            logger.warning(f"Transliteration failed for {language_code}: {e}")
            return self._transliterate_fallback(text)
    
    def _transliterate_arabic(self, text: str) -> str:
        """Transliterate Arabic with tashkeel using PyArabic"""
        try:
            # Use PyArabic for proper Arabic transliteration with diacritics
            transliterated = arabic_trans.buckwalter_trans(text)
            return transliterated
        except Exception as e:
            logger.error(f"Arabic transliteration failed: {e}")
            # Fallback: simple character mapping
            return self._simple_arabic_transliteration(text)
    
    def _simple_arabic_transliteration(self, text: str) -> str:
        """Simple Arabic to English transliteration"""
        arabic_to_english = {
            'ا': 'a', 'ب': 'b', 'ت': 't', 'ث': 'th', 'ج': 'j',
            'ح': 'h', 'خ': 'kh', 'د': 'd', 'ذ': 'dh', 'ر': 'r',
            'ز': 'z', 'س': 's', 'ش': 'sh', 'ص': 's', 'ض': 'd',
            'ط': 't', 'ظ': 'z', 'ع': 'a', 'غ': 'gh', 'ف': 'f',
            'ق': 'q', 'ك': 'k', 'ل': 'l', 'م': 'm', 'न': 'n',
            'ه': 'h', 'و': 'w', 'ي': 'y', 'ة': 't', 'ى': 'a',
            'ئ': 'y', 'ء': "'", 'ؤ': 'w', 'إ': 'i', 'أ': 'a',
            'آ': 'a', 'َ': 'a', 'ُ': 'u', 'ِ': 'i', 'ْ': '',
            'ّ': '', 'ٌ': 'un', 'ً': 'an', 'ٍ': 'in'
        }
        
        result = []
        for char in text:
            if char in arabic_to_english:
                result.append(arabic_to_english[char])
            else:
                result.append(char)
        return ''.join(result)
    
    def _transliterate_indic(self, text: str, language_code: str) -> str:
        """Transliterate Indian languages using indic-transliteration"""
        try:
            # Map language codes to sanscript schemes
            scheme_map = {
                'hi': sanscript.DEVANAGARI,
                'bn': sanscript.BENGALI,
                'te': sanscript.TELUGU,
                'ta': sanscript.TAMIL,
                'mr': sanscript.DEVANAGARI,
                'gu': sanscript.GUJARATI,
                'kn': sanscript.KANNADA,
                'ml': sanscript.MALAYALAM,
                'pa': sanscript.GURMUKHI,
                'or': sanscript.ORIYA,
                'as': sanscript.BENGALI,
                'ur': sanscript.URDU,
            }
            
            source_scheme = scheme_map.get(language_code, sanscript.DEVANAGARI)
            transliterated = transliterate(text, source_scheme, sanscript.ITRANS)
            return transliterated
        except Exception as e:
            logger.error(f"Indic transliteration failed for {language_code}: {e}")
            return text.lower()
    
    def _transliterate_chinese(self, text: str) -> str:
        """Transliterate Chinese using pinyin"""
        try:
            # Convert to pinyin
            pinyin_text = pinyin.get(text, format="strip", delimiter=" ")
            return pinyin_text
        except Exception as e:
            logger.error(f"Chinese transliteration failed: {e}")
            return text
    
    def _transliterate_cyrillic(self, text: str, language_code: str) -> str:
        """Transliterate Cyrillic scripts"""
        cyrillic_to_latin = {
            'ru': {
                'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'yo', 'ж': 'zh',
                'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o',
                'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ф': 'f', 'х': 'kh', 'ц': 'ts',
                'ч': 'ch', 'ш': 'sh', 'щ': 'shch', 'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu',
                'я': 'ya'
            },
            'uk': {
                'а': 'a', 'б': 'b', 'в': 'v', 'г': 'h', 'ґ': 'g', 'д': 'd', 'е': 'e', 'є': 'ye',
                'ж': 'zh', 'з': 'z', 'и': 'y', 'і': 'i', 'ї': 'yi', 'й': 'y', 'к': 'k', 'л': 'l',
                'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u',
                'ф': 'f', 'х': 'kh', 'ц': 'ts', 'ч': 'ch', 'ш': 'sh', 'щ': 'shch', 'ь': '', 'ю': 'yu',
                'я': 'ya'
            }
        }
        
        mapping = cyrillic_to_latin.get(language_code, cyrillic_to_latin['ru'])
        result = []
        for char in text.lower():
            if char in mapping:
                result.append(mapping[char])
            else:
                result.append(char)
        return ''.join(result)
    
    def _transliterate_special(self, text: str, language_code: str) -> str:
        """Transliterate other special scripts"""
        special_mappings = {
            'el': {  # Greek
                'α': 'a', 'β': 'v', 'γ': 'g', 'δ': 'd', 'ε': 'e', 'ζ': 'z', 'η': 'i', 'θ': 'th',
                'ι': 'i', 'κ': 'k', 'λ': 'l', 'μ': 'm', 'ν': 'n', 'ξ': 'x', 'ο': 'o', 'π': 'p',
                'ρ': 'r', 'σ': 's', 'τ': 't', 'υ': 'y', 'φ': 'f', 'χ': 'ch', 'ψ': 'ps', 'ω': 'o',
                'ά': 'a', 'έ': 'e', 'ί': 'i', 'ό': 'o', 'ύ': 'y', 'ή': 'i', 'ώ': 'o', 'ς': 's'
            },
            'he': {  # Hebrew
                'א': 'a', 'ב': 'b', 'ג': 'g', 'ד': 'd', 'ה': 'h', 'ו': 'v', 'ז': 'z', 'ח': 'ch',
                'ט': 't', 'י': 'y', 'כ': 'k', 'ל': 'l', 'מ': 'm', 'נ': 'n', 'ס': 's', 'ע': 'a',
                'פ': 'p', 'צ': 'ts', 'ק': 'k', 'ר': 'r', 'ש': 'sh', 'ת': 't'
            },
            'th': {  # Thai
                'ก': 'k', 'ข': 'kh', 'ฃ': 'kh', 'ค': 'kh', 'ฅ': 'kh', 'ฆ': 'kh', 'ง': 'ng',
                'จ': 'ch', 'ฉ': 'ch', 'ช': 'ch', 'ซ': 's', 'ฌ': 'ch', 'ญ': 'y', 'ฎ': 'd',
                'ฏ': 't', 'ฐ': 'th', 'ฑ': 'th', 'ฒ': 'th', 'ณ': 'n', 'ด': 'd', 'ต': 't',
                'ถ': 'th', 'ท': 'th', 'ธ': 'th', 'น': 'n', 'บ': 'b', 'ป': 'p', 'ผ': 'ph',
                'ฝ': 'f', 'พ': 'ph', 'ฟ': 'f', 'ภ': 'ph', 'ม': 'm', 'ย': 'y', 'ร': 'r',
                'ล': 'l', 'ว': 'w', 'ศ': 's', 'ษ': 's', 'ส': 's', 'ห': 'h', 'ฬ': 'l',
                'อ': 'o', 'ฮ': 'h'
            },
            'ko': {  # Korean - simple mapping
                '가': 'ga', '나': 'na', '다': 'da', '라': 'ra', '마': 'ma', '바': 'ba', '사': 'sa',
                '아': 'a', '자': 'ja', '차': 'cha', '카': 'ka', '타': 'ta', '파': 'pa', '하': 'ha'
            },
            'ja': {  # Japanese - simple mapping for common kana
                'あ': 'a', 'い': 'i', 'う': 'u', 'え': 'e', 'お': 'o',
                'か': 'ka', 'き': 'ki', 'く': 'ku', 'け': 'ke', 'こ': 'ko',
                'さ': 'sa', 'し': 'shi', 'す': 'su', 'せ': 'se', 'そ': 'so',
                'た': 'ta', 'ち': 'chi', 'つ': 'tsu', 'て': 'te', 'と': 'to',
                'な': 'na', 'に': 'ni', 'ぬ': 'nu', 'ね': 'ne', 'の': 'no',
                'は': 'ha', 'ひ': 'hi', 'ふ': 'fu', 'へ': 'he', 'ほ': 'ho',
                'ま': 'ma', 'み': 'mi', 'む': 'mu', 'め': 'me', 'も': 'mo',
                'や': 'ya', 'ゆ': 'yu', 'よ': 'yo', 'ら': 'ra', 'り': 'ri',
                'る': 'ru', 'れ': 're', 'ろ': 'ro', 'わ': 'wa', 'を': 'wo',
                'ん': 'n'
            }
        }
        
        mapping = special_mappings.get(language_code, {})
        result = []
        for char in text:
            if char in mapping:
                result.append(mapping[char])
            else:
                result.append(char)
        return ''.join(result)
    
    def _transliterate_fallback(self, text: str) -> str:
        """Simple fallback transliteration"""
        # Remove special characters and convert to lowercase
        cleaned = re.sub(r'[^\w\s]', '', text)
        return cleaned.lower()

# Global instances
translation_service = TranslationService()
transliteration_service = TransliterationService()