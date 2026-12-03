from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WorkspaceModelViewSet, WorkspaceMemberModelViewSet

router = DefaultRouter()
router.register('workspaces', WorkspaceModelViewSet, basename='workspaces')
router.register('workspace-members', WorkspaceMemberModelViewSet, basename='workspace-members')

urlpatterns = [
    path('', include(router.urls))
]



