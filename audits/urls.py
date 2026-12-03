from django.urls import path, include
from rest_framework.routers import DefaultRouter
from audits.views import AuditLogViewSet

router = DefaultRouter()
router.register('audits', AuditLogViewSet, basename='audits')

urlpatterns = [
    path('', include(router.urls))
]