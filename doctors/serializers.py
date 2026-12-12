from rest_framework import serializers

from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ["id", "name", "specialization", "email", "phone", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_email(self, value):
        value = value.lower()
        existing = Doctor.objects.filter(email__iexact=value)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError("A doctor with this email already exists.")
        return value
