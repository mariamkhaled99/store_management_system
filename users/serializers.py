from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from users.models import User
from rest_framework import serializers


class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    # Login using email instead of username
    username_field = "email"

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom data to token payload
        token["user_id"] = user.id
        token["email"] = user.email
        token["username"] = user.username
        token["role"] = user.role

        return token
    
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["email", "username", "password", "role"]

    def create(self, validated_data):
        # Default role = "user" if not provided
        role = validated_data.get("role", "user")
        validated_data["role"] = role

        user = User.objects.create_user(**validated_data)
        return user
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        if "@" not in value:
            raise serializers.ValidationError("Enter a valid email address.")
        return value
    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("A user with this username already exists.")
        if len(value) < 3:
            raise serializers.ValidationError("Username must be at least 3 characters long.")
        return value
    def validate_role(self, value):
        valid_roles = [choice[0] for choice in User.ROLE_CHOICES]
        if value not in valid_roles:
            raise serializers.ValidationError(f"Role must be one of {valid_roles}.")
        return value
    def validate_password(self, value):
        if len(value) < 6:
            raise serializers.ValidationError("Password must be at least 6 characters long.")
        return value