import React, { useEffect, useState } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { useRecoilValue } from 'recoil';
import { storiesApi } from '../api/stories';
import { readingModeState } from '../state/atoms';
import type { Chapter, ProcessedChapter } from '../types';

const ChapterContent: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const readingMode = useRecoilValue(readingModeState);
  const [chapter, setChapter] = useState<Chapter | null>(null);
  const [processedChapter, setProcessedChapter] = useState<ProcessedChapter | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [playingAudio, setPlayingAudio] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const chapterResponse = await storiesApi.getChapter(Number(id));
        setChapter(chapterResponse.data);

        // Get processed chapter content
        if (readingMode.mainLanguage && readingMode.learningLanguages.length > 0) {
          const processedResponse = await storiesApi.getProcessedChapter(
            Number(id),
            readingMode.mainLanguage.id,
            readingMode.learningLanguages.map(lang => lang.id)
          );
          setProcessedChapter(processedResponse.data);
        }
      } catch (err: any) {
        console.error('Failed to fetch chapter:', err);
        setError('Failed to load chapter content. Please try again.');
      } finally {
        setLoading(false);
      }
    };

    if (id) {
      fetchData();
    }
  }, [id, readingMode]);

  const playAudio = (audioKey: string) => {
    // Mock audio playback - in production, use actual audio files from processedChapter.audio_files
    setPlayingAudio(audioKey);
    console.log(`Playing audio for: ${audioKey}`);
    
    // Simulate audio playback
    setTimeout(() => {
      setPlayingAudio(null);
    }, 1000);
  };

  const renderProcessedContent = () => {
    if (!processedChapter?.processed_content) {
      return (
        <div className="text-gray-500 italic">
          <p>Content processing in progress...</p>
          <p className="text-sm mt-2">Showing original text:</p>
          <div className="mt-4 p-4 bg-gray-50 rounded-lg">
            {chapter?.original_content}
          </div>
        </div>
      );
    }

    // Use the processed_text if available, otherwise fall back to reconstructing from processed_words
    const content = processedChapter.processed_content.processed_text || chapter?.original_content;
    
    if (!content) return null;

    // Parse the formatted content: [translated]{original}transliteration
    const parts = content.split(/(\[.*?\]\{.*?\}[\w\s]*)/g);
    
    return parts.map((part: string, index: number) => {
      // Check if this part matches our format: [translated]{original}transliteration
      const match = part.match(/\[(.*?)\]\{(.*?)\}([\w\s]*)/);
      
      if (match) {
        const [, translated, original, transliteration] = match;
        const audioKey = `${original}_${readingMode.learningLanguages[0]?.code}_${index}`;
        
        return (
          <span key={index} className="inline-group mx-0.5">
            <span className="text-blue-600 font-medium">[{translated}]</span>
            <span className="text-gray-500 text-sm">{`{${original}}`}</span>
            <span className="text-green-600 text-sm" title="Transliteration">{transliteration}</span>
            <button
              onClick={() => playAudio(audioKey)}
              className="ml-1 text-gray-500 hover:text-blue-500 inline-flex items-center transition-colors"
              title={`Play pronunciation of ${translated}`}
              disabled={playingAudio === audioKey}
            >
              {playingAudio === audioKey ? (
                <svg className="w-4 h-4 animate-pulse" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clipRule="evenodd" />
                </svg>
              ) : (
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15.536 8.464a5 5 0 010 7.072m2.828-9.9a9 9 0 010 12.728M5.586 15H4a1 1 0 01-1-1v-4a1 1 0 011-1h1.586l4.707-4.707C10.923 3.663 12 4.109 12 5v14c0 .891-1.077 1.337-1.707.707L5.586 15z" />
                </svg>
              )}
            </button>
          </span>
        );
      }
      
      // Regular text (not translated)
      return <span key={index}>{part}</span>;
    });
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading chapter...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="text-red-500 text-6xl mb-4">❌</div>
          <h2 className="text-xl font-semibold text-gray-800 mb-2">Error Loading Chapter</h2>
          <p className="text-gray-600 mb-4">{error}</p>
          <button
            onClick={() => window.location.reload()}
            className="btn-primary"
          >
            Try Again
          </button>
        </div>
      </div>
    );
  }

  if (!chapter) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-xl font-semibold text-gray-800 mb-2">Chapter Not Found</h2>
          <p className="text-gray-600 mb-4">The chapter you're looking for doesn't exist.</p>
          <button
            onClick={() => navigate('/')}
            className="btn-primary"
          >
            Back to Stories
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <div className="max-w-4xl mx-auto">
          <div className="card">
            {/* Header */}
            <div className="p-6 border-b border-gray-200">
              <div className="flex flex-col sm:flex-row sm:items-start sm:justify-between gap-4">
                <div>
                  <Link
                    to={`/stories/${chapter.story}/chapters`}
                    className="inline-flex items-center text-blue-500 hover:text-blue-600 mb-4 transition-colors"
                  >
                    <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 19l-7-7m0 0l7-7m-7 7h18" />
                    </svg>
                    Back to Chapters
                  </Link>
                  <h1 className="text-3xl font-bold text-gray-900">{chapter.title}</h1>
                  <p className="text-gray-600 mt-2">
                    Chapter {chapter.chapter_number} • {chapter.word_count} words
                  </p>
                </div>
                
                <div className="flex flex-wrap gap-2">
                  <span className="bg-green-100 text-green-800 px-3 py-1 rounded-full text-sm font-medium">
                    Translation Level: {(chapter.translation_percentage * 100).toFixed(0)}%
                  </span>
                  {processedChapter?.processed_content?.metadata?.content_analysis && (
                    <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm font-medium">
                      {processedChapter.processed_content.metadata.translated_words} words translated
                    </span>
                  )}
                </div>
              </div>

              {/* Language Info */}
              <div className="mt-6 bg-blue-50 border border-blue-200 rounded-lg p-4">
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
                  <div>
                    <span className="font-medium text-blue-700">Main Language:</span>
                    <br />
                    <span className="text-blue-600">{readingMode.mainLanguage?.name}</span>
                  </div>
                  <div>
                    <span className="font-medium text-blue-700">Learning Languages:</span>
                    <br />
                    <span className="text-blue-600">
                      {readingMode.learningLanguages.map(lang => lang.name).join(', ')}
                    </span>
                  </div>
                  <div>
                    <span className="font-medium text-blue-700">Mode:</span>
                    <br />
                    <span className="text-blue-600 capitalize">{readingMode.mode}</span>
                  </div>
                </div>
              </div>
            </div>

            {/* Content */}
            <div className="p-6">
              <div className="prose prose-lg max-w-none">
                <div className="leading-relaxed text-gray-800 text-lg whitespace-pre-wrap">
                  {renderProcessedContent()}
                </div>
              </div>
            </div>

            {/* Footer */}
            <div className="p-6 border-t border-gray-200 bg-gray-50">
              {/* Navigation */}
              <div className="flex flex-col sm:flex-row justify-between items-center gap-4 mb-6">
                <button
                  onClick={() => navigate(-1)}
                  className="btn-secondary w-full sm:w-auto"
                >
                  Previous Chapter
                </button>
                
                <div className="text-center">
                  <p className="text-sm text-gray-600">
                    Reading with {readingMode.learningLanguages.length} learning language{readingMode.learningLanguages.length > 1 ? 's' : ''}
                  </p>
                </div>
                
                <button
                  onClick={() => navigate(1)}
                  className="btn-primary w-full sm:w-auto"
                >
                  Next Chapter
                </button>
              </div>

              {/* Help Tooltip */}
              <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
                <h3 className="font-semibold text-yellow-800 mb-2 flex items-center">
                  <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                  Reading Guide
                </h3>
                <ul className="text-yellow-700 text-sm list-disc list-inside space-y-1">
                  <li>
                    <span className="text-blue-600 font-medium">[translated]</span> - Word in learning language
                  </li>
                  <li>
                    <span className="text-gray-500">{`{original}`}</span> - Original word (for reference)
                  </li>
                  <li>
                    <span className="text-green-600">transliteration</span> - Pronunciation guide
                  </li>
                  <li>Click the speaker icon 🔊 to hear pronunciation</li>
                  <li>Translation covers nouns, verbs, adjectives, and adverbs based on frequency</li>
                  <li>Higher translation percentages include more function words</li>
                </ul>
              </div>

              {/* Content Analysis */}
              {processedChapter?.processed_content?.metadata?.content_analysis && (
                <div className="mt-4 bg-green-50 border border-green-200 rounded-lg p-4">
                  <h4 className="font-semibold text-green-800 mb-2">Content Analysis</h4>
                  <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm text-green-700">
                    <div>
                      <span className="font-medium">Nouns:</span> {processedChapter.processed_content.metadata.content_analysis.nouns_translated}
                    </div>
                    <div>
                      <span className="font-medium">Verbs:</span> {processedChapter.processed_content.metadata.content_analysis.verbs_translated}
                    </div>
                    <div>
                      <span className="font-medium">Adjectives:</span> {processedChapter.processed_content.metadata.content_analysis.adjectives_translated}
                    </div>
                    <div>
                      <span className="font-medium">Adverbs:</span> {processedChapter.processed_content.metadata.content_analysis.adverbs_translated}
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChapterContent;