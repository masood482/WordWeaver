import React, { useState } from 'react';
import { uploadsApi } from '../api/uploads';

const FileUpload: React.FC = () => {
  const [uploading, setUploading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [uploadResult, setUploadResult] = useState<any>(null);

  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    const formData = new FormData();
    formData.append('original_file', file);
    
    // Determine file type
    const extension = file.name.split('.').pop()?.toLowerCase();
    const fileTypeMap: { [key: string]: string } = {
      'txt': 'txt',
      'pdf': 'pdf',
      'epub': 'epub',
      'mobi': 'mobi',
      'doc': 'doc',
      'docx': 'doc'
    };
    
    const fileExt = extension ?? 'txt';
    formData.append('file_type', fileTypeMap[fileExt] || 'txt');

    setUploading(true);
    setUploadProgress(0);
    setUploadResult(null);

    try {
      const response = await uploadsApi.uploadFile(formData);

      setUploadResult({
        success: true,
        data: response.data,
        message: 'File uploaded successfully!'
      });
    } catch (error: any) {
      console.error('Upload error:', error);
      setUploadResult({
        success: false,
        message: error.response?.data?.error || 'Upload failed. Please try again.'
      });
    } finally {
      setUploading(false);
      setUploadProgress(0);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <div className="max-w-2xl mx-auto">
          <div className="card p-8">
            <h2 className="text-3xl font-bold text-gray-800 mb-2">Upload Your Story</h2>
            <p className="text-gray-600 mb-8">
              Upload your story file and we'll extract the text for language learning.
            </p>
            
            <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center mb-6 transition-colors hover:border-blue-400">
              <input
                type="file"
                onChange={handleFileUpload}
                accept=".txt,.pdf,.epub,.mobi,.doc,.docx"
                className="hidden"
                id="file-upload"
                disabled={uploading}
              />
              <label
                htmlFor="file-upload"
                className="cursor-pointer inline-flex items-center btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
                </svg>
                Choose File
              </label>
              <p className="mt-4 text-sm text-gray-500">
                Supported formats: TXT, PDF, EPUB, MOBI, DOC, DOCX
              </p>
            </div>

            {uploading && (
              <div className="mb-6">
                <div className="flex justify-between text-sm text-gray-600 mb-2">
                  <span>Uploading...</span>
                  <span>{uploadProgress.toFixed(0)}%</span>
                </div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-blue-500 h-2 rounded-full transition-all duration-300"
                    style={{ width: `${uploadProgress}%` }}
                  ></div>
                </div>
              </div>
            )}

            {uploadResult && (
              <div
                className={`p-4 rounded-lg border ${
                  uploadResult.success 
                    ? 'bg-green-50 border-green-200 text-green-800' 
                    : 'bg-red-50 border-red-200 text-red-800'
                }`}
              >
                <div className="flex items-center">
                  {uploadResult.success ? (
                    <svg className="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                    </svg>
                  ) : (
                    <svg className="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
                    </svg>
                  )}
                  <span className="font-medium">{uploadResult.message}</span>
                </div>
                
                {uploadResult.success && uploadResult.data && (
                  <div className="mt-3 text-sm">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                      <div>
                        <span className="font-medium">Title:</span> {uploadResult.data.title}
                      </div>
                      <div>
                        <span className="font-medium">File Type:</span> {uploadResult.data.file_type}
                      </div>
                      <div>
                        <span className="font-medium">Text Length:</span> {uploadResult.data.extracted_text?.length || 0} characters
                      </div>
                      <div>
                        <span className="font-medium">Status:</span> 
                        <span className={`ml-2 px-2 py-1 rounded-full text-xs ${
                          uploadResult.data.processed 
                            ? 'bg-green-100 text-green-800' 
                            : 'bg-yellow-100 text-yellow-800'
                        }`}>
                          {uploadResult.data.processed ? 'Processed' : 'Pending'}
                        </span>
                      </div>
                    </div>
                    
                    {uploadResult.data.extracted_text && (
                      <div className="mt-4">
                        <details>
                          <summary className="cursor-pointer font-medium text-sm">
                            Preview Extracted Text
                          </summary>
                          <div className="mt-2 p-3 bg-gray-100 rounded text-xs max-h-40 overflow-y-auto">
                            {uploadResult.data.extracted_text.substring(0, 500)}
                            {uploadResult.data.extracted_text.length > 500 && '...'}
                          </div>
                        </details>
                      </div>
                    )}
                  </div>
                )}
              </div>
            )}

            <div className="mt-8 bg-blue-50 border border-blue-200 rounded-lg p-4">
              <h3 className="font-semibold text-blue-800 mb-2">How it works:</h3>
              <ul className="text-blue-700 text-sm list-disc list-inside space-y-1">
                <li>Upload your story file in any supported format</li>
                <li>We'll automatically extract the text content</li>
                <li>You can then create a story from the extracted text in the admin panel</li>
                <li>The story will be available for language learning with our translation system</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default FileUpload;