import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { storiesApi } from '../api/stories';
import type { Story } from '../types';

const StoryList: React.FC = () => {
  const [stories, setStories] = useState<Story[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchStories = async () => {
      try {
        console.log('Fetching stories...');
        const response = await storiesApi.getStories();
        console.log('Stories response:', response.data);
        setStories(response.data);
      } catch (err: any) {
        console.error('Failed to fetch stories:', err);
        setError(`Failed to fetch stories: ${err.message}`);
      } finally {
        setLoading(false);
      }
    };

    fetchStories();
  }, []);

  if (loading) return (
    <div className="flex justify-center items-center p-8">
      <div className="text-lg">Loading stories...</div>
    </div>
  );
  
  if (error) return (
    <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mx-4 my-8">
      <strong>Error: </strong>{error}
    </div>
  );

  console.log('Rendering stories:', stories);

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-8 text-center">Available Stories</h1>
      
      {stories.length === 0 ? (
        <div className="text-center py-12">
          <h2 className="text-2xl font-semibold text-gray-600 mb-4">No Stories Available</h2>
          <p className="text-gray-500 mb-6">
            There are no stories in the database yet. Please add some stories through the admin panel.
          </p>
          <a
            href="/admin"
            className="bg-blue-500 hover:bg-blue-600 text-white px-6 py-3 rounded-lg transition-colors"
          >
            Go to Admin Panel
          </a>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {stories.map((story) => (
            <div
              key={story.id}
              className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow duration-300 border border-gray-200"
            >
              {/* Cover Image */}
              <div className="h-48 bg-gray-200 flex items-center justify-center overflow-hidden">
                {(story as any).cover_image_display ? (
                  <img
                    src={(story as any).cover_image_display}
                    alt={story.title}
                    className="w-full h-full object-cover"
                  />
                ) : (
                  <div className="text-gray-400 text-center p-4">
                    <svg className="w-12 h-12 mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                    </svg>
                    <p className="text-sm">No cover image</p>
                  </div>
                )}
              </div>
              
              <div className="p-6">
                <h2 className="text-xl font-semibold mb-2 text-gray-800">{story.title}</h2>
                <p className="text-gray-600 text-sm mb-2">by {story.author || 'Unknown Author'}</p>
                <p className="text-gray-700 mb-4 line-clamp-3">{story.synopsis}</p>
                
                <div className="flex flex-wrap gap-2 mb-4">
                  {story.genre && (
                    <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded">
                      {story.genre.name}
                    </span>
                  )}
                  <span className={`text-xs px-2 py-1 rounded ${
                    story.difficulty_level === 'beginner' ? 'bg-green-100 text-green-800' :
                    story.difficulty_level === 'intermediate' ? 'bg-yellow-100 text-yellow-800' :
                    'bg-red-100 text-red-800'
                  }`}>
                    {story.difficulty_level}
                  </span>
                  {story.original_language && (
                    <span className="bg-purple-100 text-purple-800 text-xs px-2 py-1 rounded">
                      {story.original_language.name}
                    </span>
                  )}
                </div>
                
                <Link
                  to={`/stories/${story.id}`}
                  className="block w-full bg-blue-500 hover:bg-blue-600 text-white text-center px-4 py-2 rounded transition-colors"
                >
                  View Details
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default StoryList;