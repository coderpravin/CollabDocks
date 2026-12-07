import uuid

from django.db import models

# Create your models here.
Document_Status_CHOICES = [
    ('draft', 'Draft'),
    ('published', 'Published'),
    ('archived', 'Archived')

]
class Document(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    content = models.TextField()
    workspace = models.ForeignKey('workspaces.Workspace', on_delete=models.CASCADE, related_name='documents')
    created_by = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='created_documents')
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, choices=Document_Status_CHOICES, default='draft')
    updated_at = models.DateTimeField(auto_now=True)

class DocumentVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='versions')
    content = models.TextField()
    version_number=models.PositiveBigIntegerField()
    saved_by = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='saved_versions')
    saved_at = models.DateTimeField(auto_now_add=True)

class Comment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='comments')
    autor = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='comments')
    content = models.TextField()
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, related_name='replies')
    created_at = models.DateField(auto_now_add=True)

class Tag(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name= models.CharField(max_length=100, unique=True)
    documents = models.ManyToManyField(Document, related_name='tags', blank=True)
    