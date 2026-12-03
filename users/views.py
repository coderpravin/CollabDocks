from django.shortcuts import render
from .models import User
from .serializers import UserModelSerializer
from rest_framework.viewsets import ModelViewSet

# Create your views here.
class UserModelViewSet(ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserModelSerializer

