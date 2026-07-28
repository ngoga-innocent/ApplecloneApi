from rest_framework import serializers
from .models import UserCredentials
class UserCredentialsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserCredentials
        fields = '__all__'
from rest_framework import serializers
from .models import GeneratedLink


class GeneratedLinkSerializer(serializers.ModelSerializer):
    # owner = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = GeneratedLink
        fields = [
            "id",
            
            "title",
            
            "slug",
            "data",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = (
            "id",
            "slug",
            "created_at",
            "updated_at",
        )