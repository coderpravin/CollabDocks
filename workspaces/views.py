from django.shortcuts import render
from .models import Workspace, WorkspaceMember
from .serializers import WorkspaceSerializer, WorkspaceMemberSerializer
from rest_framework.viewsets import ModelViewSet
from django.db import transaction
from rest_framework.decorators import action
from rest_framework.response import Response

# Create your views here.
class WorkspaceModelViewSet(ModelViewSet):
    queryset=Workspace.objects.all()
    serializer_class=WorkspaceSerializer

    @transaction.atomic
    def perform_create(self, serializer):
        workspace = serializer.save()
        # Add the creator as a member of the workspace
        WorkspaceMember.objects.create(workspace=workspace, user=self.request.user)

    @action(detail=True, methods=['get'])
    def members(self, request, pk=None):
        workspace = self.get_object()
        members = workspace.members.all()
        serializer = WorkspaceMemberSerializer(members, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        workspace = self.get_object()

        return Response({
            "workspace_name" : workspace.name,
            "member_count" :workspace.members.count(),
            "document_count" : workspace.documents.count()
        })

class WorkspaceMemberModelViewSet(ModelViewSet):
    queryset=WorkspaceMember.objects.all()
    serializer_class=WorkspaceMemberSerializer


    