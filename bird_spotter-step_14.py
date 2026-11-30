# === Stage 14: Избранное ===
# Project: BirdSpotter
import datetime


def is_favorite(bird):
    return getattr(bird, "_favorite", False)


def set_favorite(bird, value=True):
    bird._favorite = bool(value)


def remove_favorite(bird):
    set_favorite(bird, False)


def add_favorite(bird):
    set_favorite(bird, True)


class FavoriteBook:
    def __init__(self):
        self._items = []

    def add(self, bird):
        if bird not in self._items:
            self._items.append(bird)

    def remove(self, bird):
        if bird in self._items:
            self._items.remove(bird)

    def __contains__(self, bird):
        return bird in self._items

    def __iter__(self):
        return iter(list(self._items))

    def __len__(self):
        return len(self._items)


def favorite_book(bird):
    return FavoriteBook() if not getattr(bird, "_favorite_book", None) else bird._favorite_book


def set_favorite_book(bird, book):
    if book is None:
        bird._favorite_book = None
    else:
        bird._favorite_book = FavoriteBook()
        bird._favorite_book.add(bird)


def is_in_favorite_book(bird):
    book = favorite_book(bird)
    return book is not None and bird in book


def list_favorite(bird):
    book = favorite_book(bird)
    if book is None:
        return []
    return list(book)


def toggle_favorite(bird):
    if is_favorite(bird):
        remove_favorite(bird)
    else:
        add_favorite(bird)


def toggle_favorite_book(bird):
    book = favorite_book(bird)
    if is_in_favorite_book(bird):
        set_favorite_book(bird, None)
    else:
        set_favorite_book(bird, FavoriteBook())


def mark_favorite(bird):
    add_favorite(bird)
    set_favorite_book(bird, FavoriteBook())
    favorite_book(bird).add(bird)


def unmark_favorite(bird):
    remove_favorite(bird)
    set_favorite_book(bird, None)


def favorite_count(bird):
    return len(list_favorite(bird))


def is_favorite_all(bird):
    return is_favorite(bird) and is_in_favorite_book(bird)


def get_favorite(bird):
    return list_favorite(bird)


def clear_favorite(bird):
    set_favorite(bird, False)
    set_favorite_book(bird, None)


def is_favorite_status(bird):
    return (is_favorite(bird), is_in_favorite_book(bird), list_favorite(bird))
