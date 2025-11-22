import { apiClient } from './client';
import type { ProcessedChapter } from '../types';

export const languageApi = {
  processChapter: (chapterId: number, mainLanguageId: number, learningLanguageIds: number[]) =>
    apiClient.post<ProcessedChapter>('/language/processing/process_chapter/', {
      chapter_id: chapterId,
      main_language_id: mainLanguageId,
      learning_language_ids: learningLanguageIds,
    }),
};