from django.shortcuts import render
from .models import Document, DocumentVersion, Comment, Tag
from rest_framework.viewsets import ModelViewSet
from .serializers import DocumentModelSerializer, DocumentVersionModelSerializer, CommentModelSerializer, TagModelSerializer
from django.db import transaction
from users.models import User
from rest_framework.decorators import action
from rest_framework.response import Response

# Create your views here.
class DocumentViewSet(ModelViewSet):
    queryset=Document.objects.all()
    serializer_class=DocumentModelSerializer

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
        

class DocumentVersionViewSet(ModelViewSet):
    queryset=DocumentVersion.objects.all()
    serializer_class=DocumentVersionModelSerializer

class CommentViewSet(ModelViewSet):
    queryset=Comment.objects.all()
    serializer_class=CommentModelSerializer

class TagViewSet(ModelViewSet):
    queryset=Tag.objects.all()
    serializer_class=TagModelSerializer