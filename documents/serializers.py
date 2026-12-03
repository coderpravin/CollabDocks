from .models import Document, DocumentVersion, Comment, Tag
from rest_framework.serializers import ModelSerializer

class DocumentModelSerializer(ModelSerializer):
    class Meta:
        model = Document
        fields = "__all__"


class DocumentVersionModelSerializer(ModelSerializer):
    class Meta:
        model = DocumentVersion
        fields = "__all__"

class CommentModelSerializer(ModelSerializer):
    class Meta:
        model= Comment
        fields = "__all__"

class TagModelSerializer(ModelSerializer):
    class Meta:
        model= Tag
        fields = "__all__"