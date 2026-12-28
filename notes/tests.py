from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Note


class NoteApiTests(APITestCase):
    def test_note_crud(self):
        list_url = reverse("note-list")

        create_response = self.client.post(
            list_url,
            {"title": "Shopping", "content": "Milk and eggs"},
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        note_id = create_response.data["id"]

        list_response = self.client.get(list_url)
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_response.data), 1)

        detail_url = reverse("note-detail", args=[note_id])
        detail_response = self.client.get(detail_url)
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)

        update_response = self.client.patch(
            detail_url,
            {"title": "Shopping list"},
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.data["title"], "Shopping list")

        delete_response = self.client.delete(detail_url)
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Note.objects.filter(id=note_id).exists())


class UserListApiTests(APITestCase):
    def test_users_endpoint_returns_user_list_without_sensitive_fields(self):
        user_model = get_user_model()
        user_model.objects.create_user(
            username="alice",
            password="test-password",
            first_name="Alice",
            last_name="Example",
            email="alice@example.com",
        )

        response = self.client.get(reverse("user-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data,
            [
                {
                    "id": 1,
                    "username": "alice",
                    "first_name": "Alice",
                    "last_name": "Example",
                }
            ],
        )
        self.assertNotIn("email", response.data[0])
        self.assertNotIn("password", response.data[0])

    def test_root_users_endpoint_is_available(self):
        response = self.client.get(reverse("users"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)


class LandingPageTests(APITestCase):
    def test_landing_page(self):
        response = self.client.get(reverse("landing"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTemplateUsed(response, "notes/landing.html")


class HealthApiTests(APITestCase):
    def test_health_endpoint(self):
        response = self.client.get(reverse("health"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), {"status": "ok"})

# Create your tests here.
