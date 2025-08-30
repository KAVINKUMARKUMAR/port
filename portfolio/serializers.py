from rest_framework import serializers
from .models import Project, Tech, Experience,Message

class TechSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = Tech
        fields = ['id', 'name', 'logo_url']

    def get_logo_url(self, obj):
        request = self.context.get('request')
        logo_url = obj.logo.url if obj.logo else ''
        if request is not None:
            return request.build_absolute_uri(logo_url)
        return logo_url

class ProjectSerializer(serializers.ModelSerializer):
    tech = TechSerializer(many=True, read_only=True)
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ['id', 'title', 'description', 'image_url', 'highlights', 'tech']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None

class ExperienceSerializer(serializers.ModelSerializer):
    skills = TechSerializer(many=True, read_only=True)

    class Meta:
        model = Experience
        fields = [
            'date_range',
            'company',
            'location',
            'remote',
            'job_title',
            'descriptions',
            'skills',
        ]

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'name', 'email', 'message', 'date', 'time', 'created_at']