from django.db import models
from django.urls import reverse


from catalog.models.genre import Genre # Usado para gerar URLs, no flask seria usado url_for


class Book(models.Model):
    """Model representing a book (but not a specific copy of a book)."""
    title = models.CharField(max_length=200)


    # Chave estrangeira usada porque um livro só pode ter um autor, mas autores podem ter vários livros
    # Autor como uma string em vez de objeto porque ele ainda não foi importado
    # on_delete define o comportamento a ser adotado quando o objeto relacionado é excluído.
    author = models.ForeignKey('Author', on_delete=models.SET_NULL, null=True)



    summary = models.TextField(max_length=1000, help_text='Enter a brief description of the book')
    # o rotulo do campo é definido como 'ISBN'
    isbn = models.CharField('ISBN', max_length=13, help_text='13 Character <a href="https://www.isbn-international.org/content/what-isbn">ISBN number</a>')


    # ManyToManyField usado porque um gênero pode conter muitos livros. Livros podem cobrir muitos gêneros.
    # A classe Genre foi importada, então podemos especificar o objeto.
    genre = models.ManyToManyField(Genre, help_text='Select a genre for this book')


    def __str__(self):
        """String for representing the Model object."""
        return self.title


    def get_absolute_url(self):
        """Retorna o url para acessar um registro de detalhe para este livro."""
        return reverse('book-detail', args=[str(self.id)])
