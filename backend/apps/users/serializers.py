from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile
from apps.stories.serializers import LanguageSerializer

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    learning_languages = LanguageSerializer(many=True, read_only=True)
    native_language = LanguageSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'id', 'user', 'bio', 'profile_picture', 'learning_languages',
            'native_language', 'level'
        ]