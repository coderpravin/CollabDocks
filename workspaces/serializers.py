from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from .models import Workspace, WorkspaceMember


class WorkspaceSerializer(ModelSerializer):
    member_count = serializers.SerializerMethodField()
    class Meta:
        model = Workspace
        fields = "__all__"  

    def get_member_count(self, obj):
        return obj.members.count()


class WorkspaceMemberSerializer(ModelSerializer):
    class Meta:
        model = WorkspaceMember
        fields = "__all__"