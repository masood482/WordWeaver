import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useSetRecoilState } from 'recoil';
import { storiesApi } from '../api/stories';
import { readingModeState } from '../state/atoms';
import type { StoryDetail as StoryDetailType, Language, ReadingMode } from '../types';

const StoryDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const setReadingMode = useSetRecoilState(readingModeState);
  
  const [story, setStory] = useState<StoryDetailType | null>(null);
  const [languages, setLanguages] = useState<Language[]>([]);
  const [loading, setLoading] = useState(true);
  const [mode, setMode] = useState<'simple' | 'advanced'>('simple');
  const [mainLanguage, setMainLanguage] = useState<Language | null>(null);
  const [learningLanguages, setLearningLanguages] = useState<Language[]>([]);
  const [advancedLanguageCount, setAdvancedLanguageCount] = useState(1);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [storyResponse, languagesResponse] = await Promise.all([
          storiesApi.getStory(Number(id)),
          storiesApi.getLanguages(),
        ]);
        
        console.log('Languages fetched:', languagesResponse.data);
        console.log('Story fetched:', storyResponse.data);
        
        setStory(storyResponse.data);
        setLanguages(languagesResponse.data);
        
        // Set default main language to story's original language
        if (storyResponse.data.original_language) {
          setMainLanguage(storyResponse.data.original_language);
        }
      } catch (err: any) {
        console.error('Failed to fetch data:', err);
        setError('Failed to load story details. Please try again.');
      } finally {
        setLoading(false);
      }
    };

    if (id) {
      fetchData();
    }
  }, [id]);

  const handleStartReading = () => {
    if (!mainLanguage || (mode === 'simple' && learningLanguages.length === 0)) {
      alert('Please select all required languages');
      return;
    }

    const readingMode: ReadingMode = {
      mode,
      mainLanguage,
      learningLanguages,
    };

    setReadingMode(readingMode);
    navigate(`/stories/${id}/chapters`);
  };

  const removeLearningLanguage = (index: number) => {
    setLearningLanguages(learningLanguages.filter((_, i) => i !== index));
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading story details...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="text-red-500 text-6xl mb-4">❌</div>
          <h2 className="text-xl font-semibold text-gray-800 mb-2">Error Loading Story</h2>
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

  if (!story) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-xl font-semibold text-gray-800 mb-2">Story Not Found</h2>
          <p className="text-gray-600 mb-4">The story you're looking for doesn't exist.</p>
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

  console.log('Available languages:', languages);
  console.log('Current main language:', mainLanguage);
  console.log('Current learning languages:', learningLanguages);

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <div className="max-w-4xl mx-auto">
          <div className="card">
            {/* Story Header */}
            <div className="p-8 border-b border-gray-200">
              <button
                onClick={() => navigate('/')}
                className="inline-flex items-center text-blue-500 hover:text-blue-600 mb-6 transition-colors"
              >
                <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 19l-7-7m0 0l7-7m-7 7h18" />
                </svg>
                Back to Stories
              </button>

              <div className="flex flex-col lg:flex-row gap-8">
                {/* Cover Image */}
                <div className="lg:w-1/3">
                  <div className="bg-gradient-to-br from-blue-100 to-purple-100 rounded-lg overflow-hidden shadow-lg">
                    {story.cover_image_display ? (
                      <img
                        src={story.cover_image_display}
                        alt={story.title}
                        className="w-full h-64 lg:h-80 object-cover"
                      />
                    ) : (
                      <div className="w-full h-64 lg:h-80 flex items-center justify-center text-gray-400">
                        <svg className="w-16 h-16" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                        </svg>
                      </div>
                    )}
                  </div>
                </div>

                {/* Story Info */}
                <div className="lg:w-2/3">
                  <h1 className="text-4xl font-bold text-gray-900 mb-2">{story.title}</h1>
                  <p className="text-xl text-gray-600 mb-4">by {story.author}</p>
                  
                  <div className="flex flex-wrap gap-2 mb-6">
                    {story.genre && (
                      <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm font-medium">
                        {story.genre.name}
                      </span>
                    )}
                    <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                      story.difficulty_level === 'beginner' ? 'bg-green-100 text-green-800' :
                      story.difficulty_level === 'intermediate' ? 'bg-yellow-100 text-yellow-800' :
                      'bg-red-100 text-red-800'
                    }`}>
                      {story.difficulty_level}
                    </span>
                    {story.original_language && (
                      <span className="bg-purple-100 text-purple-800 px-3 py-1 rounded-full text-sm font-medium">
                        {story.original_language.name}
                      </span>
                    )}
                    {story.tags.map(tag => (
                      <span key={tag.id} className="bg-gray-100 text-gray-800 px-3 py-1 rounded-full text-sm font-medium">
                        {tag.name}
                      </span>
                    ))}
                  </div>

                  <div className="mb-6">
                    <h2 className="text-xl font-semibold text-gray-800 mb-3">Synopsis</h2>
                    <p className="text-gray-700 leading-relaxed">{story.synopsis}</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Language Learning Section */}
            <div className="p-8 bg-gradient-to-r from-blue-50 to-indigo-50">
              <h2 className="text-3xl font-bold text-gray-800 mb-8 text-center">Start Learning</h2>
              
              <div className="max-w-2xl mx-auto">
                {/* Mode Selection */}
                <div className="mb-8">
                  <label className="block text-lg font-semibold text-gray-700 mb-4">Select Learning Mode</label>
                  <div className="flex gap-6">
                    <label className="flex-1 cursor-pointer">
                      <input
                        type="radio"
                        name="mode"
                        value="simple"
                        checked={mode === 'simple'}
                        onChange={(e) => {
                          setMode(e.target.value as 'simple' | 'advanced');
                          setLearningLanguages(learningLanguages.slice(0, 1));
                        }}
                        className="sr-only"
                      />
                      <div className={`p-4 rounded-lg border-2 text-center transition-all ${
                        mode === 'simple' 
                          ? 'border-blue-500 bg-blue-50 shadow-md' 
                          : 'border-gray-300 bg-white hover:border-blue-300'
                      }`}>
                        <div className="text-2xl mb-2">🌱</div>
                        <h3 className="font-semibold text-gray-800 mb-2">Simple Mode</h3>
                        <p className="text-sm text-gray-600">Learn one language at a time</p>
                      </div>
                    </label>
                    <label className="flex-1 cursor-pointer">
                      <input
                        type="radio"
                        name="mode"
                        value="advanced"
                        checked={mode === 'advanced'}
                        onChange={(e) => setMode(e.target.value as 'simple' | 'advanced')}
                        className="sr-only"
                      />
                      <div className={`p-4 rounded-lg border-2 text-center transition-all ${
                        mode === 'advanced' 
                          ? 'border-blue-500 bg-blue-50 shadow-md' 
                          : 'border-gray-300 bg-white hover:border-blue-300'
                      }`}>
                        <div className="text-2xl mb-2">🚀</div>
                        <h3 className="font-semibold text-gray-800 mb-2">Advanced Mode</h3>
                        <p className="text-sm text-gray-600">Learn multiple languages simultaneously</p>
                      </div>
                    </label>
                  </div>
                </div>

                {/* Main Language Selection */}
                <div className="mb-6">
                  <label className="block text-lg font-semibold text-gray-700 mb-3">
                    Select Main Language
                  </label>
                  <select
                    value={mainLanguage?.id || ''}
                    onChange={(e) => {
                      const lang = languages.find(l => l.id === Number(e.target.value));
                      setMainLanguage(lang || null);
                      // Remove learning languages that are the same as the new main language
                      setLearningLanguages(learningLanguages.filter(l => l.id !== Number(e.target.value)));
                    }}
                    className="w-full p-4 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  >
                    <option value="">Choose your main language...</option>
                    {languages.map(language => (
                      <option key={language.id} value={language.id}>
                        {language.name} ({language.native_name})
                      </option>
                    ))}
                  </select>
                </div>

                {/* Learning Language Selection */}
                {mode === 'simple' ? (
                  <div className="mb-8">
                    <label className="block text-lg font-semibold text-gray-700 mb-3">
                      Select Learning Language
                    </label>
                    <select
                      value={learningLanguages[0]?.id || ''}
                      onChange={(e) => {
                        const lang = languages.find(l => l.id === Number(e.target.value));
                        if (lang) setLearningLanguages([lang]);
                      }}
                      className="w-full p-4 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                    >
                      <option value="">Choose language to learn...</option>
                      {languages
                        .filter(lang => lang.id !== mainLanguage?.id)
                        .map(language => (
                          <option key={language.id} value={language.id}>
                            {language.name} ({language.native_name})
                          </option>
                        ))
                      }
                    </select>
                  </div>
                ) : (
                  <div className="mb-8">
                    <label className="block text-lg font-semibold text-gray-700 mb-3">
                      Number of Languages to Learn (1-5)
                    </label>
                    <select
                      value={advancedLanguageCount}
                      onChange={(e) => {
                        const count = Number(e.target.value);
                        setAdvancedLanguageCount(count);
                        setLearningLanguages(learningLanguages.slice(0, count));
                      }}
                      className="w-full p-4 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors mb-6"
                    >
                      {[1, 2, 3, 4, 5].map(num => (
                        <option key={num} value={num}>
                          {num} language{num > 1 ? 's' : ''}
                        </option>
                      ))}
                    </select>

                    <div className="space-y-4">
                      {[...Array(advancedLanguageCount)].map((_, index) => (
                        <div key={index} className="flex gap-4 items-start">
                          <div className="flex-1">
                            <label className="block text-sm font-medium text-gray-700 mb-2">
                              Learning Language {index + 1}
                            </label>
                            <select
                              value={learningLanguages[index]?.id || ''}
                              onChange={(e) => {
                                const lang = languages.find(l => l.id === Number(e.target.value));
                                if (lang) {
                                  const newLearningLanguages = [...learningLanguages];
                                  newLearningLanguages[index] = lang;
                                  setLearningLanguages(newLearningLanguages);
                                }
                              }}
                              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                            >
                              <option value="">Select language {index + 1}...</option>
                              {languages
                                .filter(lang => lang.id !== mainLanguage?.id)
                                .map(language => (
                                  <option key={language.id} value={language.id}>
                                    {language.name} ({language.native_name})
                                  </option>
                                ))
                              }
                            </select>
                          </div>
                          {learningLanguages[index] && (
                            <button
                              onClick={() => removeLearningLanguage(index)}
                              className="mt-7 px-4 py-2 bg-red-500 hover:bg-red-600 text-white rounded-lg transition-colors"
                            >
                              Remove
                            </button>
                          )}
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {/* Start Reading Button */}
                <div className="text-center">
                  <button
                    onClick={handleStartReading}
                    disabled={!mainLanguage || learningLanguages.length === 0}
                    className="w-full py-4 px-8 bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 disabled:from-gray-400 disabled:to-gray-500 text-white text-lg font-semibold rounded-lg shadow-lg transition-all duration-300 transform hover:scale-105 disabled:scale-100 disabled:cursor-not-allowed"
                  >
                    {!mainLanguage || learningLanguages.length === 0 
                      ? 'Select Languages to Continue' 
                      : `Start Reading in ${learningLanguages.length} Language${learningLanguages.length > 1 ? 's' : ''}`
                    }
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default StoryDetail;