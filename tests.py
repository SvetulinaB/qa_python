import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    # 1. проверяем граничные значения длины наименования книг (expected_count - добавилось 1/не добавилось 0)
    @pytest.mark.parametrize('name, expected_count',
                             [
                                 ['', 0],
                                 ['A', 1],
                                 ['A'*40, 1],
                                 ['A'*41, 0]
                             ]
                             )
    def test_add_new_book_name_length(self, name, expected_count):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert len(collector.get_books_genre()) == expected_count 

    # 2. проверяем установку книге допустимого жанра.
    def test_set_book_genre_valid_genre_sets_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Понедельник начинается в субботу')
        collector.set_book_genre('Понедельник начинается в субботу', 'Фантастика')
        assert collector.get_book_genre('Понедельник начинается в субботу') == 'Фантастика'

    # 3. проверяем жанр книги по её имени (позитивный).
    def test_get_book_genre_returns_valid_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Двенадцать стульев')
        collector.set_book_genre('Двенадцать стульев', 'Комедии')
        assert collector.get_book_genre('Двенадцать стульев') == 'Комедии'
        
    # 4. проверяем, что для несуществующей книги возвращается None (негативный).
    def test_get_book_genre_missing_book_returns_none(self):
        collector = BooksCollector()
        assert collector.get_book_genre('Несуществующая книга') is None

    # 5. проверяем вывод списка книг с определённым жанром.
    @pytest.mark.parametrize('genre, expected_books',
                             [
                                 ['Комедии', ['Автостопом по галактике']],
                                 ['Ужасы', ['Сияние']],
                                 ['Детективы', ['Убийство в Восточном экспрессе']],
                                 ['Мультфильмы', ['Волшебник страны Оз']]                                 
                             ]
                             )
    def test_get_books_with_specific_genre_valid_genre_return_books_list(self, genre, expected_books):
        collector = BooksCollector()
        books = {
            'Автостопом по галактике': 'Комедии',
            'Сияние': 'Ужасы',
            'Убийство в Восточном экспрессе': 'Детективы',
            'Волшебник страны Оз': 'Мультфильмы'
        }
        for name, book_genre in books.items():
            collector.add_new_book(name)
            if book_genre:
                collector.set_book_genre(name, book_genre)
        assert collector.get_books_with_specific_genre(genre) == expected_books

    # 6. Проверяем получение словаря.
    def test_get_books_genre_returns_valid_dict(self):
        collector = BooksCollector()
        collector.add_new_book('Дракула')
        collector.set_book_genre('Дракула', 'Ужасы')
        assert collector.get_books_genre() == {'Дракула': 'Ужасы'}

    # 7. Проверяем работу метода, возвращающего список книг, которые подходят детям (позитивный).
    @pytest.mark.parametrize('genre, expected_books',
                             [
                                 ['Фантастика', ['Вино из одуванчиков']],
                                 ['Мультфильмы', ['Ну, погоди!']],
                                 ['Комедии', ['Иван Васильевич меняет профессию']]

                             ]

    )
    def test_get_books_for_children_valid_genre_returns_books(self, genre, expected_books):
        collector = BooksCollector()

        # берем название книги из первого элемента ожидаемого списка
        book_name = expected_books[0] 

        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_books_for_children() == expected_books

    # 8. Проверяем работу метода, возвращающего пустой список, когда книги не подходят детям (негативный).
    @pytest.mark.parametrize('genre, expected_books',
                                 [
                                     ['Ужасы', []],
                                     ['Детективы', []],
                                     ['Триллер', []],
                                     ['', []]
    
                                 ]
    
        )
    def test_get_books_for_children_invalid_genre_returns_empty_list(self, genre, expected_books):
        collector = BooksCollector()
    
        # задаем одну книгу и проверяем, что она не попадет в список
        book_name = 'Тестовая книга'    
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_books_for_children() == expected_books

    # 9. Проверяем добавление книги в Избранное.
    def test_add_book_in_favorites_valid_book_added(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert collector.get_list_of_favorites_books() == ['Дюна'] 

    # 10. Проверяем удаление книги из Избранного.
    def test_delete_book_from_favorites_valid_book_removed(self):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        collector.delete_book_from_favorites('Война и мир')
        assert collector.get_list_of_favorites_books() == []

    # 11. Проверка получения списка избранных книг.
    def test_get_list_of_favorites_books_returns_valid_list(self):
        collector = BooksCollector()

        books = ['Властелин колец', 'Гарри Поттер']
        for book in books:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        assert collector.get_list_of_favorites_books() == books




                             

        
    
        
