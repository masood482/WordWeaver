from django.db import models
from django.contrib.auth.models import User
import PyPDF2
import ebooklib
from ebooklib import epub
import docx
import os
from django.core.files.base import ContentFile

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
    
class UploadedFile(models.Model):
    FILE_TYPES = [
        ('txt', 'Text File'),
        ('pdf', 'PDF'),
        ('epub', 'EPUB'),
        ('mobi', 'MOBI'),
        ('doc', 'Word Document'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    original_file = models.FileField(upload_to='uploaded_files/')
    file_type = models.CharField(max_length=10, choices=FILE_TYPES)
    extracted_text = models.TextField(blank=True)
    title = models.CharField(max_length=200, blank=True)
    processed = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} - {self.user.username}"
    
    def extract_text_from_file(self):
        """Extract text based on file type"""
        try:
            if self.file_type == 'txt':
                self.original_file.open('r')
                self.extracted_text = self.original_file.read().decode('utf-8')
                self.original_file.close()
                
            elif self.file_type == 'pdf':
                pdf_reader = PyPDF2.PdfReader(self.original_file)
                text = ''
                for page in pdf_reader.pages:
                    text += page.extract_text()
                self.extracted_text = text
                
            elif self.file_type == 'epub':
                book = epub.read_epub(self.original_file.path)
                text = ''
                for item in book.get_items():
                    if item.get_type() == ebooklib.ITEM_DOCUMENT:
                        # This is a rough extraction - might need refinement
                        content = item.get_content().decode('utf-8')
                        # Basic HTML tag removal (very basic)
                        import re
                        clean_content = re.sub('<[^<]+?>', '', content)
                        text += clean_content + '\n'
                self.extracted_text = text
                
            elif self.file_type == 'doc':
                doc = docx.Document(self.original_file)
                text = ''
                for para in doc.paragraphs:
                    text += para.text + '\n'
                self.extracted_text = text
                
            else:
                self.extracted_text = f"Unsupported file type: {self.file_type}"
                
        except Exception as e:
            self.extracted_text = f"Error extracting text: {str(e)}"
    
    def save(self, *args, **kwargs):
        # Set title from filename if not provided
        if not self.title:
            self.title = os.path.basename(self.original_file.name)
        
        # Extract text on first save
        if not self.extracted_text and self.original_file:
            self.extract_text_from_file()
        
        super().save(*args, **kwargs)