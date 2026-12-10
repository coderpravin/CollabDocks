from django.shortcuts import render
from .models import Workspace, WorkspaceMember
from .serializers import WorkspaceSerializer, WorkspaceMemberSerializer
from rest_framework.viewsets import ModelViewSet
from django.db import transaction
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import IntegrityError
from rest_framework import status
from users.models import User


# Create your views here.
class WorkspaceModelViewSet(ModelViewSet):
    queryset=Workspace.objects.select_related(
        'owner'
    ).prefetch_related(
        'members',
        'documents'
    )
    serializer_class=WorkspaceSerializer

    @transaction.atomic
    def perform_create(self, serializer):
        workspace = serializer.save()
        # Add the creator as a member of the workspace
        WorkspaceMember.objects.create(workspace=workspace, user=User.objects.first())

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

    @action(detail=True, methods=['post'])
    def add_member(self, request, pk=None):
        workspace = self.get_object()
        try:
            WorkspaceMember.objects.create(
                workspace=workspace,
                user_id = request.data.get('user'),
                role = request.data.get('role')
            )

            return Response(
                {"message" : "Mamber Added Successfully"},
                status=status.HTTP_201_CREATED  
            )
        except IntegrityError:
            return Response(
                {"error" : "User is already a member of this workspace"},
                status=status.HTTP_409_CONFLICT
            )


class WorkspaceMemberModelViewSet(ModelViewSet):
    queryset=WorkspaceMember.objects.all()
    serializer_class=WorkspaceMemberSerializer


    