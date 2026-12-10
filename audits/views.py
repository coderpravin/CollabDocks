from django.shortcuts import render
from .models import AuditLog
from .serializers import AuditLogSerializer
from rest_framework.viewsets import ModelViewSet

# Create your views here.
class AuditLogViewSet(ModelViewSet):
    queryset = AuditLog.objects.select_related(
        'actor'
    )
    serializer_class = AuditLogSerializer

    def get_queryset(self):
        queryset = AuditLog.objects.select_related(
            'actor'
        )

        actor = self.request.query_params.get('actor')

        if actor:
            queryset = queryset.filter(actor__id=actor)

        start_date = self.request.query_params.get('start_date')

        if start_date:
            queryset = queryset.filter(timestamp__gte=start_date)

        end_date = self.request.query_params.get('end_date')

        if end_date:
            queryset = queryset.filter(timestamp__lte=end_date)

        return queryset

