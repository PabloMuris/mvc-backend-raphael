from rest_framework.viewsets import ModelViewSet
from ..models import Author, Book, BookLoan
from .serializers import AuthorSerializer, BookSerializer, BookLoanSerializer
from rest_framework.permissions import IsAuthenticated # Boa prática garantir login
from .permissions import IsAlunoReadOnly

class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated, IsAlunoReadOnly]


class BookLoanViewSet(ModelViewSet):
    queryset = BookLoan.objects.all()
    serializer_class = BookLoanSerializer
    permission_classes = [IsAuthenticated, IsAlunoReadOnly]

    def perform_create(self, serializer):
        # O DRF injeta self.request na view, então pegamos o user de lá
        # Passamos os dois campos no método save() do serializer
        serializer.save(
            created_by=self.request.user, 
            updated_by=self.request.user
        )

    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)
