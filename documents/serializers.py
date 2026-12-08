from .models import Document, DocumentVersion, Comment, Tag
from rest_framework.serializers import ModelSerializer, ValidationError
from rest_framework import serializers
class DocumentModelSerializer(ModelSerializer):
    class Meta:
        model = Document
        fields = "__all__"

    def validate_status(self, value):
        allowed = ["draft", "published", 'archived']
        if value not in allowed:
            raise ValidationError("status is invalid")
        return value


class DocumentVersionModelSerializer(ModelSerializer):
    class Meta:
        model = DocumentVersion
        fields = "__all__"

class CommentModelSerializer(ModelSerializer):
    class Meta:
        model= Comment
        fields = "__all__"

class TagModelSerializer(ModelSerializer):
    tag_count = serializers.SerializerMethodField()
    class Meta:
        model= Tag
        fields = "__all__"
    def get_tag_count(self, obj):
        return obj.documents.count()