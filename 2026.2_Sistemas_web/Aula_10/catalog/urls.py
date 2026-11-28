from django.urls import path

from catalog import views

urlpatterns = [
    # name é o nome da view que será chamada quando a URL for acessada
    path('', views.index, name='index'),
    # por ser uma classe, é necessário chamar o método as_view() para que a view seja instanciada
    path('books/', views.BookListView.as_view(), name='books'),
    path('book/<int:pk>', views.BookDetailView.as_view(), name='book-detail'),
    path('mybooks/', views.LoanedBooksByUserListView.as_view(), name='my-borrowed'),
]
