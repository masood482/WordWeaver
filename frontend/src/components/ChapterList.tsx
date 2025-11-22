import React, { useEffect, useState } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { useRecoilValue } from 'recoil';
import { storiesApi } from '../api/stories';
import { readingModeState, selectedStoryState } from '../state/atoms';
import type { Chapter, StoryDetail } from '../types';

const ChapterList: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const readingMode = useRecoilValue(readingModeState);
  const [story, setStory] = useState<StoryDetail | null>(null);
  const [chapters, setChapters] = useState<Chapter[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const storyResponse = await storiesApi.getStory(Number(id));
        setStory(storyResponse.data);
        setChapters(storyResponse.data.chapters);
      } catch (err) {
        console.error('Failed to fetch chapters:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [id]);

  if (loading) return <div className="flex justify-center p-8">Loading chapters...</div>;
  if (!story) return <div className="text-red-500 p-4">Story not found</div>;

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="bg-white rounded-lg shadow-lg p-6 mb-8">
        <h1 className="text-3xl font-bold mb-2">{story.title}</h1>
        <p className="text-gray-600 mb-4">by {story.author}</p>
        
        {/* Reading Mode Info */}
        <div className="bg-blue-50 p-4 rounded-lg mb-6">
          <h2 className="text-lg font-semibold mb-2">Reading Settings</h2>
          <p><strong>Main Language:</strong> {readingMode.mainLanguage?.name}</p>
          <p><strong>Learning Languages:</strong> {readingMode.learningLanguages.map(lang => lang.name).join(', ')}</p>
          <p><strong>Mode:</strong> {readingMode.mode}</p>
        </div>

        <h2 className="text-2xl font-semibold mb-6">Chapters</h2>
        
        <div className="space-y-4">
          {chapters.map((chapter) => (
            <div
              key={chapter.id}
              className="border border-gray-200 rounded-lg p-6 hover:border-blue-500 transition-colors"
            >
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h3 className="text-xl font-semibold mb-2">
                    Chapter {chapter.chapter_number}: {chapter.title}
                  </h3>
                  <p className="text-gray-600 mb-2">
                    {chapter.word_count} words • 
                    Translation: {(chapter.translation_percentage * 100).toFixed(0)}%
                  </p>
                  <p className="text-sm text-gray-500 line-clamp-2">
                    {chapter.original_content.substring(0, 150)}...
                  </p>
                </div>
                
                <Link
                  to={`/chapters/${chapter.id}`}
                  className="bg-blue-500 hover:bg-blue-600 text-white px-6 py-2 rounded-lg transition-colors ml-4"
                >
                  Read
                </Link>
              </div>
              
              {/* Progress bar showing translation percentage */}
              <div className="mt-4">
                <div className="flex justify-between text-sm text-gray-600 mb-1">
                  <span>Translation Level</span>
                  <span>{(chapter.translation_percentage * 100).toFixed(0)}%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-blue-500 h-2 rounded-full transition-all duration-300"
                    style={{ width: `${chapter.translation_percentage * 100}%` }}
                  ></div>
                </div>
              </div>
            </div>
          ))}
        </div>
        
        {chapters.length === 0 && (
          <div className="text-center py-8 text-gray-500">
            No chapters available for this story.
          </div>
        )}
      </div>
    </div>
  );
};

export default ChapterList;