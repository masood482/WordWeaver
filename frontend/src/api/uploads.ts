import { apiClient } from './client';

export interface UploadedFile {
  id: number;
  original_file: string;
  file_type: string;
  extracted_text: string;
  title: string;
  processed: boolean;
  uploaded_at: string;
}

export const uploadsApi = {
  uploadFile: (formData: FormData) => 
    apiClient.post<UploadedFile>('/uploads/files/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    }),
  
  getFiles: () => apiClient.get<UploadedFile[]>('/uploads/files/'),
  
  processFile: (fileId: number) => 
    apiClient.post(`/uploads/files/${fileId}/process_file/`),
};