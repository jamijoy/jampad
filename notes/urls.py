from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import NoteViewSet, UserListView

router = DefaultRouter()
router.register(r"notes", NoteViewSet, basename="note")

urlpatterns = router.urls
urlpatterns += [path("users/", UserListView.as_view(), name="user-list")]
