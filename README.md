# Sprint_4

Проект по юнит-тестированию класса `BooksCollector` с помощью `pytest`.

## Реализованные тесты (`tests.py`)

- `test_add_new_book_add_two_books` - добавление двух книг.
- `test_add_new_book_name_length` (параметризованный) - границы длины названия (0, 1, 40, 41 символ).
- `test_set_book_genre_valid_genre_sets_genre` - установка допустимого жанра.
- `test_get_book_genre_returns_valid_genre` - получение жанра книги по имени.
- `test_get_book_genre_missing_book_returns_none` - для несуществующей книги возвращается `None`.
- `test_get_books_with_specific_genre_valid_genre_return_books_list` (параметризованный) - фильтрация книг по жанру.
- `test_get_books_genre_returns_valid_dict` - возврат текущего словаря `books_genre`.
- `test_get_books_for_children_valid_genre_returns_books` (параметризованный) - книги, подходящие детям.
- `test_get_books_for_children_invalid_genre_returns_empty_list` (параметризованный) - книги с возрастным рейтингом/без жанра не попадают к детям.
- `test_add_book_in_favorites_valid_book_added` - добавление книги в избранное.
- `test_delete_book_from_favorites_valid_book_removed` - удаление книги из избранного.
- `test_get_list_of_favorites_books_returns_valid_list` - получение списка избранных книг.