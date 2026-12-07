from rest_framework.serializers import (ModelSerializer, ValidationError)
from .models import User


class UserModelSerializer(ModelSerializer):
    
    class Meta:
        model = User
        fields = "__all__"

    def email_validator(self, value):
        if value and User.objects.filter(email=value).exists():
            raise ValidationError("This email is already in use.")
        return value

    def validate_phone(self, value):
        if value and User.objects.filter(phone=value).exists():
            raise ValidationError("This phone number is already in use.")
        if len(value) != 10 and not value.isdigit():
            raise ValidationError("Phone number must be 10 digits long.")
        return value

    

    