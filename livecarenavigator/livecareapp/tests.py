from django.test import TestCase
from django.contrib.auth.hashers import check_password
from django.urls import reverse
from .models import user as User


class AccountAndNavigationTests(TestCase):
    def test_registration_logs_in_and_shows_username_on_home(self):
        response = self.client.post(reverse('register'), {
            'username': 'Manasa',
            'email': 'manasa@example.com',
            'password1': 'safe-test-password',
            'password2': 'safe-test-password',
            'address': 'Hyderabad',
        }, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome, Manasa')
        account = User.objects.get(email='manasa@example.com')
        self.assertTrue(check_password('safe-test-password', account.password1))
        self.assertEqual(self.client.session['user_id'], account.id)

    def test_registration_rejects_mismatched_passwords(self):
        response = self.client.post(reverse('register'), {
            'username': 'Manasa',
            'email': 'manasa@example.com',
            'password1': 'first-password',
            'password2': 'different-password',
            'address': '',
        })

        self.assertContains(response, 'Passwords do not match.')
        self.assertFalse(User.objects.exists())

    def test_registration_handles_existing_email_without_database_error(self):
        registration = {
            'username': 'Manasa',
            'email': 'manasa@example.com',
            'password1': 'safe-test-password',
            'password2': 'safe-test-password',
            'address': '',
        }
        self.client.post(reverse('register'), registration)
        registration['username'] = 'AnotherUser'

        response = self.client.post(reverse('register'), registration)

        self.assertContains(response, 'An account with that email already exists.')
        self.assertEqual(User.objects.count(), 1)

    def test_registered_user_can_log_in_again(self):
        self.client.post(reverse('register'), {
            'username': 'Manasa',
            'email': 'manasa@example.com',
            'password1': 'safe-test-password',
            'password2': 'safe-test-password',
            'address': '',
        })
        self.client.get(reverse('logout'))

        response = self.client.post(reverse('login_view'), {
            'username': 'Manasa',
            'password': 'safe-test-password',
        }, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome, Manasa')

    def test_location_buttons_use_named_routes(self):
        response = self.client.get(reverse('location'))

        self.assertContains(response, 'href="/home/"')
        self.assertContains(response, 'href="/hospitalavailable/"')
