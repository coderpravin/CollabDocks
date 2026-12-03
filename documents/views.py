from django.shortcuts import render
from .models import Document, DocumentVersion, Comment, Tag
from rest_framework.viewsets import ModelViewSet
from .serializers import DocumentModelSerializer, DocumentVersionModelSerializer, CommentModelSerializer, TagModelSerializer

# Create your views here.
class DocumentViewSet(ModelViewSet):
    queryset=Document.objects.all()
    serializer_class=DocumentModelSerializer

class DocumentVersionViewSet(ModelViewSet):
    queryset=DocumentVersion.objects.all()
    serializer_class=DocumentVersionModelSerializer

class CommentViewSet(ModelViewSet):
    queryset=Comment.objects.all()
    serializer_class=CommentModelSerializer

class TagViewSet(ModelViewSet):
    queryset=Tag.objects.all()
    serializer_class=TagModelSerializer