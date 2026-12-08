from django.db.models.signals import post_save
from django.dispatch import receiver

from audits.models import AuditLog
from documents.models import Document

print("SIGNALS FILE LOADED")

@receiver(post_save, sender=Document)
def document_audit_log(sender, instance, created, **kwargs):
    print("SIGNALS Hit")
    if created:
        action = 'created'
    else:
        action = 'updated'

    AuditLog.objects.create(
        actor = instance.created_by,
        action = action,
        models_name = 'Document',
        object_id = str(instance.id)
    )   