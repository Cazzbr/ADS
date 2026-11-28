from django.db import models
import uuid # Usado para gerar identificadores únicos para cada cópia de livro
from datetime import date
from django.conf import settings


class BookInstance(models.Model):
    """Model representing a specific copy of a book (i.e. that can be borrowed from the library)."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, help_text='Unique ID for this particular book across whole library')
    book = models.ForeignKey('Book', on_delete=models.SET_NULL, null=True)
    # imprint é usado para armazenar informações sobre a edição ou impressão específica do livro.
    imprint = models.CharField(max_length=200)
    due_back = models.DateField(null=True, blank=True)
    borrower = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)


    @property
    def is_overdue(self):
        """Determines if the book is overdue based on due date and current date."""
        if self.due_back and date.today() > self.due_back:
            return True
        return False



    # status é usado para armazenar o status atual da cópia do livro, como se está disponível, emprestada, em manutenção ou reservada.
    LOAN_STATUS = (
        ('m', 'Maintenance'),
        ('o', 'On loan'),
        ('a', 'Available'),
        ('r', 'Reserved'),
    )


    # choices define os valores possíveis para o campo status. O primeiro elemento do tupla é o valor real armazenado no banco de dados, e o segundo elemento é o valor legível pelo usuário.
    status = models.CharField(
        max_length=1,
        choices=LOAN_STATUS,
        blank=True,
        default='m',
        help_text='Book availability',
    )


    class Meta:
        # ordering define a ordem padrão para os registros retornados do banco de dados. Neste caso, os registros serão ordenados pelo campo due_back.
        ordering = ['due_back']


    def __str__(self):
        """String for representing the Model object."""
        return f'{self.id} ({self.book.title})'
