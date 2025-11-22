import { apiClient } from './client';
import type { Story, StoryDetail, Chapter, Language, Genre, Tag, ProcessedChapter } from '../types';

export const storiesApi = {
  // Languages
  getLanguages: () => apiClient.get<Language[]>('/stories/languages/'),
  
  // Genres
  getGenres: () => apiClient.get<Genre[]>('/stories/genres/'),
  
  // Tags
  getTags: () => apiClient.get<Tag[]>('/stories/tags/'),
  
  // Stories
  getStories: (params?: {
    genre?: string;
    language?: string;
    difficulty?: string;
    search?: string;
  }) => apiClient.get<Story[]>('/stories/stories/', { params }),
  
  getStory: (id: number) => apiClient.get<StoryDetail>(`/stories/stories/${id}/`),
  
  getStoryChapters: (storyId: number) => 
    apiClient.get<Chapter[]>(`/stories/stories/${storyId}/chapters/`),
  
  // Chapters
  getChapter: (id: number) => apiClient.get<Chapter>(`/stories/chapters/${id}/`),
  
  // Processed Chapters - Use the correct endpoint
  getProcessedChapter: (chapterId: number, mainLanguageId: number, learningLanguageIds: number[]) =>
    apiClient.post<ProcessedChapter>('/stories/processed-chapters/process_chapter/', {
      chapter_id: chapterId,
      main_language_id: mainLanguageId,
      learning_language_ids: learningLanguageIds,
    }),
};