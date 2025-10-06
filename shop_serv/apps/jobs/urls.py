from rest_framework.routers import DefaultRouter
from .views import JobsViewSet

router = DefaultRouter()

router.register(r"jobs", JobsViewSet, basename="job")
urlpatterns = router.urls
