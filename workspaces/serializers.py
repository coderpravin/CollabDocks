from rest_framework.serializers import ModelSerializer
from .models import Workspace, WorkspaceMember


class WorkspaceSerializer(ModelSerializer):
    class Meta:
        model = Workspace
        fields = "__all__"  


class WorkspaceMemberSerializer(ModelSerializer):
    class Meta:
        model = WorkspaceMember
        fields = "__all__"