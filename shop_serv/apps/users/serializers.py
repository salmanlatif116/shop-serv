from rest_framework import serializers
from djoser.serializers import UserCreateSerializer as BaseSerializer
from .models import User


class UserCreateSerializer(BaseSerializer):
    full_name = serializers.ReadOnlyField()
    specialities = serializers.ListField(child=serializers.ChoiceField(choices=[s[0] for s in User.SPECIALITIES]), required=False, allow_empty=True)

    class Meta:
        model = User
        fields = (
            "id",
            "pkid",
            "username",
            "email",
            "password",
            "first_name",
            "last_name",
            "full_name",
            "phone",
            "role",
            "address",
            "city",
            "zip_code",
            "state",
            "country",
            "business_name",
            "license_number",
            "years_of_experience",
            "hourly_rate",
            "service_radius",
            "specialities",
            "professional_bio",
            "date_joined",
            "updated_at",
        )
        extra_kwargs = {
            "password": {"write_only": True},
            "date_joined": {"read_only": True},
            "updated_at": {"read_only": True},
            "id": {"read_only": True},
            "pkid": {"read_only": True},
            "full_name": {"read_only": True},
            "license_number": {"required": False, "allow_blank": True},
            "years_of_experience": {"required": False, "allow_null": True},
            "hourly_rate": {"required": False, "allow_null": True},
        }

    def validate(self, attrs):
        role = attrs.get("role")
        if role != "customer":
            missing = {}
            if not attrs.get("license_number"):
                missing["license_number"] = "This field is required for professionals."
            if not attrs.get("years_of_experience"):
                missing["years_of_experience"] = "This field is required for professionals."
            if not attrs.get("hourly_rate"):
                missing["hourly_rate"] = "This field is required for professionals."
            if not attrs.get("specialities"):
                missing["specialities"] = "This field is required for professionals."
            if missing:
                raise serializers.ValidationError(missing)

        return attrs



class UserSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    specialities = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        allow_empty=True
    )

    class Meta:
        model = User
        exclude = ("password", "groups", "user_permissions")
