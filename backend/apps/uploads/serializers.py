from rest_framework import serializers
from .models import UploadedFile

class UploadedFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadedFile
        fields = [
            'id', 'original_file', 'file_type', 'extracted_text',
            'title', 'processed', 'uploaded_at'
        ]
        read_only_fields = ['extracted_text', 'processed', 'uploaded_at']