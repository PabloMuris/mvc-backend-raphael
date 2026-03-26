from django.db import models
from core.models import BaseModelWithSoftDelete
# Create your models here.

from django.conf import settings

class Author(BaseModelWithSoftDelete):
    name = models.CharField(max_length=255)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Book(BaseModelWithSoftDelete):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    summary = models.TextField(blank=True)
    published_at = models.DateField(null=False, blank=False)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.title


class BookLoan(BaseModelWithSoftDelete):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    loaned_at = models.DateTimeField(auto_now_add=True)
    returned_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Empréstimo de {self.book.title} para {self.user.get_full_name()}"
