from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class LoginViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='reader', password='safe-password-123')

    def test_login_page_renders(self):
        response = self.client.get(reverse('login'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'login.html')

    def test_valid_credentials_log_user_in_and_redirect_to_books(self):
        response = self.client.post(
            reverse('login'),
            {'username': self.user.username, 'password': 'safe-password-123'},
        )

        self.assertRedirects(response, reverse('book'))
        self.assertEqual(self.client.session['_auth_user_id'], str(self.user.pk))
