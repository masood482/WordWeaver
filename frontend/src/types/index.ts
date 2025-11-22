export interface Language {
  id: number;
  code: string;
  name: string;
  native_name: string;
}

export interface Genre {
  id: number;
  name: string;
  description: string;
}

export interface Tag {
  id: number;
  name: string;
}

export interface Story {
  id: number;
  title: string;
  author: string;
  synopsis: string;
  genre: Genre;
  tags: Tag[];
  original_language: Language;
  difficulty_level: string;
  cover_image?: string;
  created_at: string;
}

export interface Chapter {
  story: any;
  id: number;
  chapter_number: number;
  title: string;
  original_content: string;
  word_count: number;
  translation_percentage: number;
  created_at: string;
}

export interface StoryDetail extends Story {
  cover_image_display: any;
  chapters: Chapter[];
  updated_at: string;
}

export interface ProcessedChapter {
  id: number;
  chapter: Chapter;
  main_language: Language;
  learning_languages: Language[];
  processed_content: any; // Will define proper type later
  audio_files: Record<string, string>;
  created_at: string;
}

export interface ReadingMode {
  mode: 'simple' | 'advanced';
  mainLanguage: Language | null;
  learningLanguages: Language[];
}