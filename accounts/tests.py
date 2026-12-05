from django.test import TestCase
from django.urls import reverse, resolve
from django.contrib.auth import get_user_model

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser
from .views import SignUpView


class CustomModelAndFormsTest(TestCase):
    def test_signup_form(self):
        #user = CustomUser.objects.create_user(username='test', email='', password='') روش دوم بهتر است
        UserModel = get_user_model()
        user = (
            UserModel.objects.create_user(
                username='username',
                email='username@gmail.com',
                password='')
        )
        self.assertEqual(UserModel.objects.count(), 1)
        self.assertEqual(user.username, 'username')
        self.assertEqual(user.email, 'username@gmail.com')

    def test_form_class_names(self):
        self.assertEqual(CustomUserCreationForm.__name__, 'CustomUserCreationForm')
        self.assertEqual(CustomUserChangeForm.__name__, 'CustomUserChangeForm')


class SignUpPageTest(TestCase):
    def test_accounts_by_url_used(self):
        response = self.client.get('/accounts/signup/')
        self.assertEqual(response.status_code,200)

    def test_accounts_by_name_used(self):
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code,200)

    def test_login_form_page_name_template_used(self):
        response = self.client.get(reverse('login'))
        self.assertTemplateUsed(response, 'registration/login.html')

    def test_title_page_login_template_used(self):
        response = self.client.get(reverse('login'))
        self.assertContains(response, 'LogIn')

    def test_signup_form_page_name_template_used(self):
        response = self.client.get(reverse('signup'))
        self.assertTemplateUsed(response, 'registration/signup.html')

    def test_title_page_signup_template_used(self):
        response = self.client.get(reverse('signup'))
        self.assertContains(response, 'SignUp')

    def test_csrf_token_login_html_template_used(self):
        response = self.client.get(reverse('login'))
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_csrf_token_signup_html_template_used(self):
        response = self.client.get(reverse('signup'))
        self.assertContains(response, 'csrfmiddlewaretoken')

    def test_signup_page_view(self):
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.resolver_match.func.view_class, SignUpView)






