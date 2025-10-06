from django.db import models
import uuid
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django_countries.fields import CountryField
from django.contrib.postgres.fields import ArrayField
from .managers import CustomUserManager


class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('customer', 'Customer'),
        ('technician', 'Technician'),
    )
    SPECIALITIES = (
        ('washing_machines', 'Washing Machines'),
        ('dryers', 'Dryers'),
        ('refrigerators', 'Refrigerators'),
        ('ovens', 'Ovens'),
        ('microwaves', 'Microwaves'),
        ('dish_washers', 'Dish Washers'),
        ('air_conditioners', 'Air Conditioners'), 
        ('heating_systems', 'Heating Systems'), 
        ('garbage_disposals', 'Garbage Disposals'),
        ('small_appliances', 'Small Appliances'), 
        ('hvac_systems', 'HVAC Systems'),
    )

    pkid = models.AutoField(primary_key=True, editable=False)
    id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    username = models.CharField(max_length=100, unique=True, verbose_name=_("Username"))
    first_name = models.CharField(max_length=100, verbose_name=_("First Name"))
    last_name = models.CharField(max_length=100, verbose_name=_("Last Name"))
    email = models.EmailField(max_length=100, unique=True, verbose_name=_("Email"))

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    date_joined = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='technician')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.CharField(max_length=255, verbose_name=_("Address"))
    city = models.CharField(max_length=20, verbose_name=_("City"))
    zip_code = models.CharField(max_length=20, verbose_name=_("Zip Code"))
    state = models.CharField(max_length=20, verbose_name=_("State"))
    country = CountryField(max_length=20, verbose_name=_("Country"))
    business_name = models.CharField(max_length=100, verbose_name=_("Business Name"), blank=True, null=True)
    license_number = models.CharField(max_length=50, unique=True, verbose_name=_("License Number"), blank=True, null=True)
    years_of_experience = models.IntegerField(verbose_name=_("Years of Experience"),blank=True, null=True)
    hourly_rate = models.DecimalField(decimal_places=2, max_digits=10, verbose_name=_("Hourly Rate"), blank=True, null=True)
    service_radius = models.DecimalField(max_digits=100, decimal_places=2, verbose_name=_("Services Radius in Miles"), blank=True, null=True)
    specialities = ArrayField(base_field=models.CharField(max_length=50, choices=SPECIALITIES), blank=True, null=True, default=list, verbose_name=_("Specialities"))
    professional_bio = models.TextField(max_length=2000, null=True, blank=True, verbose_name=_("Professional Bio"))

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "first_name", "last_name"]

    objects = CustomUserManager()

    class Meta:
        verbose_name = _("User")
        verbose_name_plural = _("Users")

    def __str__(self):
        return self.username

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
