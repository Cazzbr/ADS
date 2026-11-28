#Gerado por IA
import random
from datetime import datetime, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from catalog.models import Genre, Author, Book, BookInstance


class Command(BaseCommand):
    help = 'Popula o banco de dados do LocalLibrary de forma otimizada.'


    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Populando banco...'))

        # 1. Limpeza rápida
        [m.objects.all().delete() for m in [BookInstance, Book, Author, Genre]]
        User.objects.filter(is_superuser=False).delete()
        Group.objects.filter(name='Bibliotecários').delete()


        # 2. Grupo, Permissão e Usuários
        grupo, _ = Group.objects.get_or_create(name='Bibliotecários')
        try:
            grupo.permissions.add(Permission.objects.get(codename='change_bookinstance', content_type=ContentType.objects.get_for_model(BookInstance)))
        except:
            self.stdout.write('Aviso: Permissão "change_bookinstance" não encontrada no seu Model.')


        leitores = [User.objects.create_user(username=n, email=f'{n}@em.com', password='123') for n in ['ana', 'bruno', 'carlos']]
        grupo.user_set.add(User.objects.create_user(username='marcia', password='123', is_staff=True))


        # 3. Gêneros e Autores
        generos = [Genre.objects.create(name=n) for n in ['Ficção Científica', 'Fantasia', 'Romance', 'Mistério']]

        autores = [Author.objects.create(first_name=f, last_name=l, date_of_birth=n) for f, l, n in [
            ('Isaac', 'Asimov', '1920-01-02'), ('J.R.R.', 'Tolkien', '1892-01-03'), ('Machado', 'de Assis', '1839-06-21')
        ]]


        # 4. Livros e Cópias
        livros_dados = [
            ('Fundação', 'O colapso do Império.', '9788520937365'),
            ('O Senhor dos Anéis', 'A jornada do Anel.', '9788595084711'),
            ('Dom Casmurro', 'Olhos de ressaca.', '9788524411839')
        ]


        for i, (titulo, resumo, isbn) in enumerate(livros_dados):
            livro = Book.objects.create(title=titulo, summary=resumo, isbn=isbn, author=autores[i % len(autores)])
            livro.genre.add(random.choice(generos))


            # Cria de 2 a 3 cópias por livro
            for _ in range(random.randint(2, 3)):
                status = random.choice(['m', 'o', 'a', 'r'])
                is_o = status == 'o'

                # Prepara os argumentos básicos da cópia
                params = {
                    'book': livro,
                    'imprint': f'Editora Fictícia, Ed. {random.randint(1, 3)}',
                    'status': status,
                    'due_back': datetime.now().date() + timedelta(days=random.randint(-5, 15)) if status in ['m', 'o'] else None
                }

                # Se o campo borrower existir no seu model, ele injeta dinamicamente para não dar erro
                if hasattr(BookInstance, 'borrower') and is_o:
                    params['borrower'] = random.choice(leitores)


                BookInstance.objects.create(**params)


        self.stdout.write(self.style.SUCCESS('Banco populado com sucesso! Senha padrão: 123'))
