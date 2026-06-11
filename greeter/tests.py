from django.test import TestCase
from django.urls import reverse

from .models import UserName


class HomeViewTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("greeter:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Добро пожаловать")
        self.assertContains(response, "Введите имя")
        self.assertNotContains(response, "Django welcome app")
        self.assertContains(response, "csrfmiddlewaretoken")

    def test_empty_name_shows_error_and_does_not_save(self):
        response = self.client.post(reverse("greeter:home"), {"name": ""})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Пожалуйста, введите имя.")
        self.assertEqual(UserName.objects.count(), 0)

    def test_valid_name_is_saved_and_greeted(self):
        response = self.client.post(reverse("greeter:home"), {"name": "Maria"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Привет, Maria!")
        self.assertTrue(UserName.objects.filter(name="Maria").exists())
