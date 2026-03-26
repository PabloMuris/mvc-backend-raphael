from rest_framework import routers
from .viewsets import AuthorViewSet, BookViewSet, BookLoanViewSet
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'authors', AuthorViewSet)
router.register(r'books', BookViewSet)
router.register(r'book-loans', BookLoanViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
