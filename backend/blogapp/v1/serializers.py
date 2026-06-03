from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Blog


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password"
        ]

    def create(self, validated_data):

        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )


class BlogSerializer(serializers.ModelSerializer):

    author = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = Blog

        fields = "__all__"