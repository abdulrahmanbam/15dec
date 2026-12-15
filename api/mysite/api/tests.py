from django.test import TestCase
from django.urls import reverse

from .models import BlogPost


class BlogPostListCreateViewTests(TestCase):
    def test_list_returns_newest_posts_first(self):
        older_post = BlogPost.objects.create(title='Older', content='Older post')
        newer_post = BlogPost.objects.create(title='Newer', content='Newer post')

        response = self.client.get(reverse('blogpost-list-create'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [post['id'] for post in response.json()],
            [newer_post.id, older_post.id],
        )
