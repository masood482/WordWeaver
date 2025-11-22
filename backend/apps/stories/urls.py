from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'languages', views.LanguageViewSet)
router.register(r'genres', views.GenreViewSet)
router.register(r'tags', views.TagViewSet)
router.register(r'stories', views.StoryViewSet)
router.register(r'chapters', views.ChapterViewSet)
router.register(r'processed-chapters', views.ProcessedChapterViewSet)

urlpatterns = [
    path('', include(router.urls)),
]