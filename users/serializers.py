from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate, get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)

    class Meta:
        model = User
        fields = ['id','username','password','email','picture']

    def create(self, validated_data):
        user = User.objects.create(**validated_data)
        return user
    
class LoginSerializer(serializers.Serializer):
    surername = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(
            username = attrs['username'],
            password = attrs['password']
        )

        if not user:
            raise serializers.ValidationError("Noto'g'ri foydalanuvchi nomi yoki parol.")

        attrs['user'] = user
        return attrs
    