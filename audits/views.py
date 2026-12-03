from django.shortcuts import render
from .models import AuditLog
from .serializers import AuditLogSerializer
from rest_framework.viewsets import ModelViewSet

# Create your views here.
class AuditLogViewSet(ModelViewSet):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
