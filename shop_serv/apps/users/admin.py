from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _

from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import User


class UserAdmin(BaseUserAdmin):
    ordering = ["email"]
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User

    list_display = [
        "pkid",
        "id",
        "email",
        "username",
        "first_name",
        "last_name",
        "role",
        "phone",
        "city",
        "country",
        "license_number",
        "years_of_experience",
        "hourly_rate",
        "is_staff",
        "is_active",
    ]
    list_display_links = ["id", "email", "username"]
    list_filter = [
        "role",
        "city",
        "country",
        "is_staff",
        "is_active",
        "is_superuser",
    ]
    search_fields = [
        "email",
        "username",
        "first_name",
        "last_name",
        "phone",
        "license_number",
        "business_name",
    ]

    fieldsets = (
        (
            _("Login Credentials"),
            {"fields": ("email", "password")},
        ),
        (
            _("Personal Information"),
            {
                "fields": (
                    "username",
                    "first_name",
                    "last_name",
                    "phone",
                    "address",
                    "city",
                    "zip_code",
                    "state",
                    "country",
                )
            },
        ),
        (
            _("Business/Professional Details"),
            {
                "fields": (
                    "role",
                    "business_name",
                    "license_number",
                    "years_of_experience",
                    "hourly_rate",
                    "service_radius",
                    "specialities",
                    "professional_bio",
                )
            },
        ),
        (
            _("Permissions and Groups"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        (_("Important Dates"), {"fields": ("last_login", "date_joined", "updated_at")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "email",
                    "username",
                    "first_name",
                    "last_name",
                    "password1",
                    "password2",
                    "role",
                    "is_staff",
                    "is_active",
                ),
            },
        ),
    )


admin.site.register(User, UserAdmin)
