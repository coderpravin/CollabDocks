from django.shortcuts import render
from .models import Workspace, WorkspaceMember
from .serializers import WorkspaceSerializer, WorkspaceMemberSerializer
from rest_framework.viewsets import ModelViewSet

# Create your views here.
class WorkspaceModelViewSet(ModelViewSet):
    queryset=Workspace.objects.all()
    serializer_class=WorkspaceSerializer

class WorkspaceMemberModelViewSet(ModelViewSet):
    queryset=WorkspaceMember.objects.all()
    serializer_class=WorkspaceMemberSerializer