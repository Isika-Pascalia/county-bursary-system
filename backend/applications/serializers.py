from rest_framework import serializers
from .models import Application, ApplicationDocument


class ApplicationDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationDocument
        fields = ["id", "file", "uploaded_at"]


class ApplicationSerializer(serializers.ModelSerializer):
    documents = ApplicationDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = Application
        fields = [
            "id",
            "student",
            "institution",
            "course",
            "amount_requested",
            "status",
            "comments",
            "documents",
            "created_at",
        ]
        read_only_fields = ["student", "status", "comments"]

    def create(self, validated_data):
        request = self.context["request"]
        validated_data["student"] = request.user
        return super().create(validated_data)
