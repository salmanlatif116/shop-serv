from rest_framework import serializers
from django.utils import timezone
from .models import JobModel

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobModel
        fields = "__all__"

    def update(self, instance, validated_data):
        instance = super().update(instance, validated_data)
        if instance.status == "completed" and not instance.ended_at:
            instance.ended_at = timezone.now()
            instance.save(update_fields=["ended_at"])

        return instance
