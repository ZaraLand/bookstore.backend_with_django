from django.test import TestCase
from django.urls import reverse
from pages.views import HomePageView


class HomePageTest(TestCase):

    def test_home_page_url_by_name(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)


    def test_home_page_url(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)


    def test_home_html_page_title(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'HomePage')


    def test_home_html_page_content(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'This is home page')


    def test_home_html_login_user(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'LogIn')


    def test_home_html_logout_user(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'SignUp')


    def test_home_view_class(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.resolver_match.func.view_class, HomePageView)


    def test_home_html_page_template_used(self):
        response = self.client.get(reverse('home'))
        self.assertTemplateUsed(response, 'home.html')

    def test_signup_html_page_template_used(self):
        response = self.client.get(reverse('signup'))
        self.assertTemplateUsed(response, 'registration/signup.html')

