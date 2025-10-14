from rest_framework import serializers
from .models import Target, InfoSource

class InfoSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = InfoSource
        fields = ['id', 'name', 'url', 'description']

class TargetSerializer(serializers.ModelSerializer):
    sources = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=InfoSource.objects.all(),
        required=False
    )

    class Meta:
        model = Target
        fields = ['id', 'name', 'description', 'sources', 'created_at', 'updated_at']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['sources'] = InfoSourceSerializer(instance.sources.all(), many=True).data
        return representation