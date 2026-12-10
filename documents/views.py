from django.shortcuts import render
from .models import Document, DocumentVersion, Comment, Tag
from rest_framework.viewsets import ModelViewSet
from .serializers import DocumentModelSerializer, DocumentVersionModelSerializer, CommentModelSerializer, TagModelSerializer
from django.db import transaction
from users.models import User
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from django.db.models import Count  
from workspaces.models import Workspace

# Create your views here.
class DocumentViewSet(ModelViewSet):
    serializer_class=DocumentModelSerializer
    def get_queryset(self):

        queryset=Document.objects.select_related(
        'workspace', 'created_by'
        ).prefetch_related(
        'tags', 
        'comments',
        'versions'
        )

        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status)
        workspace = self.request.query_params.get('workspace')

        if workspace:
            queryset = queryset.filter(workspace__id=workspace)

        search = self.request.query_params.get('search')

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search)
            )
        return queryset.distinct()


    
    @transaction.atomic
    def perform_create(self, serializer):
        user = User.objects.first()
        document = serializer.save(
            created_by=user
        )
        version_number = (
            document.versions.count() + 1
        )
        # Create the initial version of the document
        DocumentVersion.objects.create(
            document=document, 
            version_number=version_number, 
            content=document.content, 
            saved_by=user
            )

    @transaction.atomic
    def perform_update(self, serializer):
        document = serializer.save()
        version_number = (
            document.versions.count() + 1
        )
        user = User.objects.first()

        # Create a new version of the document on update
        DocumentVersion.objects.create(
            document=document, 
            version_number=version_number, 
            content=document.content, 
            saved_by=user
            )

    @action(detail=True, methods=['get'])
    def versions(self, request, pk=None):
        document = self.get_object()
        versions = document.versions.all().order_by('-version_number')
        serializer = DocumentVersionModelSerializer(versions, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        document = Document.objects.annotate(
            comment_count=Count('comments'),
            version_count=Count('versions'),
            tag_count=Count('tags')
        ).get(pk=pk)

        return Response({
            "document_id": document.id,
            "comment_count": document.comment_count,
            "version_count": document.version_count,
            "tag_count": document.tag_count
        })
        

    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        workspace = Workspace.objects.annotate(
            member_count=Count('members'),
            document_count=Count('documents')
        ).get(pk=pk)

        return Response({
            "workspace_id": workspace.id,
            "workspace_name" :workspace.name,
            "member_count" : workspace.member_count,
            "document_count": workspace.document_count
        })

class DocumentVersionViewSet(ModelViewSet):
    queryset=DocumentVersion.objects.all()
    serializer_class=DocumentVersionModelSerializer

class CommentViewSet(ModelViewSet):
    queryset=Comment.objects.all()
    serializer_class=CommentModelSerializer

class TagViewSet(ModelViewSet):
    queryset=Tag.objects.all()
    serializer_class=TagModelSerializer