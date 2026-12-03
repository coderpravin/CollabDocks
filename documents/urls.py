from django.urls import path, include
from .views import DocumentViewSet, DocumentVersionViewSet, CommentViewSet, TagViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('documents', DocumentViewSet, basename='documents')
router.register('document-versions', DocumentVersionViewSet, basename='document-versions'),
router.register('comments', CommentViewSet, basename='comments')
router.register('tags', TagViewSet, basename='tags')

urlpatterns = [
    path('', include(router.urls))
]

