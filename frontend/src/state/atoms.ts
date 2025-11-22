import { atom } from 'recoil';
import type { ReadingMode, Language, Story } from '../types';

export const readingModeState = atom<ReadingMode>({
  key: 'readingModeState',
  default: {
    mode: 'simple',
    mainLanguage: null,
    learningLanguages: [],
  },
});

export const selectedStoryState = atom<Story | null>({
  key: 'selectedStoryState',
  default: null,
});

export const availableLanguagesState = atom<Language[]>({
  key: 'availableLanguagesState',
  default: [],
});