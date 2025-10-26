from django.test import TestCase
from django.contrib.auth.models import User
from .models import Category, Post
from django.urls import reverse

class CategoryModelTest(TestCase):
    def setUp(self):
        Category.objects.create(name="Test Category")

    def test_category_name(self):
        category = Category.objects.get(id=1)
        self.assertEqual(category.name, "Test Category")

    def test_category_verbose_name_plural(self):
        self.assertEqual(str(Category._meta.verbose_name_plural), "Categories")

class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.category = Category.objects.create(name="Test Category")
        self.post = Post.objects.create(
            title="Test Post",
            slug="test-post",
            author=self.user,
            body="This is a test post body.",
            status="published",
            category=self.category
        )

    def test_post_title(self):
        self.assertEqual(self.post.title, "Test Post")

    def test_post_slug(self):
        self.assertEqual(self.post.slug, "test-post")

    def test_post_author(self):
        self.assertEqual(self.post.author.username, "testuser")

    def test_post_status(self):
        self.assertEqual(self.post.status, "published")

    def test_post_category(self):
        self.assertEqual(self.post.category.name, "Test Category")

    def test_get_absolute_url(self):
        expected_url = reverse('blog:post_detail', args=[self.post.publish.year,
                                                        self.post.publish.month,
                                                        self.post.publish.day,
                                                        self.post.slug])
        self.assertEqual(self.post.get_absolute_url(), expected_url)