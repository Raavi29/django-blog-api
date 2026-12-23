from django.contrib.auth.models import User
from rest_framework.test import APITestCase


class BlogPostTests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user("alice", password="pw")
        self.bob = User.objects.create_user("bob", password="pw")

    def test_requires_auth(self):
        self.assertEqual(self.client.get("/api/posts/").status_code, 403)

    def test_owner_only_and_crud(self):
        self.client.force_authenticate(self.alice)
        r = self.client.post("/api/posts/", {"title": "Hello", "content": "World"})
        self.assertEqual(r.status_code, 201)
        pid = r.data["id"]
        # bob cannot see alice's post
        self.client.force_authenticate(self.bob)
        self.assertEqual(self.client.get(f"/api/posts/{pid}/").status_code, 404)
        # alice can
        self.client.force_authenticate(self.alice)
        self.assertEqual(self.client.get(f"/api/posts/{pid}/").status_code, 200)

    def test_pagination_and_search(self):
        self.client.force_authenticate(self.alice)
        for i in range(7):
            self.client.post("/api/posts/", {"title": f"T{i}", "content": "body"})
        r = self.client.get("/api/posts/")
        self.assertEqual(len(r.data["results"]), 5)   # page size 5
        r = self.client.get("/api/posts/?search=T3")
        self.assertEqual(r.data["count"], 1)
