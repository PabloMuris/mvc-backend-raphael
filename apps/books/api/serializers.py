from rest_framework import serializers
from ..models import Author, Book, BookLoan
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'


class BookLoanSerializer(serializers.Serializer):
    # Adicionamos o ID para que ele apareça no GET
    id = serializers.IntegerField(read_only=True)
    
    book = serializers.PrimaryKeyRelatedField(queryset=Book.objects.all())
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())

    # read_only=True garante que o DRF não tente validar esse campo no POST
    loaned_at = serializers.DateTimeField(read_only=True)

    """ returned_at é opcional e pode ser nulo. É essencial que essas opções estejam setadas pois
     a API no update não aceita apenas uma string vazia como resposta
    """
    returned_at = serializers.DateTimeField(required=False, allow_null=True)

    def create(self, validated_data):
        # Não permite use super().create() 
        return BookLoan.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.book = validated_data.get('book', instance.book)
        instance.user = validated_data.get('user', instance.user)
        instance.returned_at = validated_data.get('returned_at', instance.returned_at)
        instance.save()
        return instance
    


"""class UserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'email']

class BookLoanNestedSerializer(serializers.ModelSerializer):
    # Declaramos os campos usando os serializers para forçar o aninhamento
    book = BookSerializer(read_only=True)
    user = UserSimpleSerializer(read_only=True)

    class Meta:
        model = BookLoan
        fields = ['id', 'book', 'user', 'loaned_at', 'returned_at']
        """


""" class BookLoanIdSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookLoan
        # O DRF mapeia automaticamente as ForeignKeys (book e user) 
        # para PrimaryKeyRelatedField, lidando apenas com os IDs.
        fields = ['id', 'book', 'user', 'loaned_at', 'returned_at']
        
        # read_only_fields substitui a necessidade de declarar o campo 
        # apenas para passar read_only=True
        read_only_fields = ['loaned_at']"""