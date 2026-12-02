from django.db import models
import uuid
# Create your models here.
class AuditLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    actor = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='audit_logs')
    action = models.CharField(max_length=255)
    models_name = models.CharField(max_length=255)
    object_id = models.CharField(max_length=36)
    timestamp = models.DateTimeField(auto_now_add=True)