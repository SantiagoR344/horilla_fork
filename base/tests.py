from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import DynamicPagination
from django.contrib.auth.models import User

class DynamicPaginationModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(username='testuser')

    def test_pagination_cannot_be_negative(self):
        with self.assertRaises(ValidationError):
            dp = DynamicPagination(user_id=self.user, pagination=-1)
            dp.full_clean()

    def test_pagination_cannot_be_zero(self):
        with self.assertRaises(ValidationError):
            dp = DynamicPagination(user_id=self.user, pagination=0)
            dp.full_clean()
