from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'language_processing'

router = DefaultRouter()
router.register(r'processing', views.LanguageProcessingViewSet, basename='processing')

urlpatterns = [
    path('', include(router.urls)),
    path('process_chapter/', views.LanguageProcessingViewSet.as_view({'post': 'process_chapter'}), name='process_chapter'),
]