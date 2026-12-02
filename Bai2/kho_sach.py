"""Cac nghiep vu kho sach, khong thuc hien nhap xuat tren terminal."""
SAMPLE_BOOKS = [
    ['FB001', 'Dac Nhan Tam', 12, 86000],
    ['FB002', 'Nha Gia Kim', 25, 79000],
    ['FB003', 'Tuoi Tre Dang Gia Bao Nhieu', 8, 90000],
    ['FB004', 'Cay Cam Ngot Cua Toi', 25, 108000],
    ['FB005', 'Mat Biec', 4, 110000],
]


def make_books():
    return [book.copy() for book in SAMPLE_BOOKS]


def normalize_code(code):
    return code.strip().upper()


def format_money(price):
    return f'{price:,}'.replace(',', '.') + 'd'


def positive_int(value, label='So luong'):
    # Chi chap nhan so nguyen duong, khong ep so thuc thanh so nguyen.
    if type(value) is int and value > 0:
        return value
    if isinstance(value, str) and value.strip().isascii() and value.strip().isdigit():
        try:
            number = int(value.strip())
            if number > 0:
                return number
        except ValueError:
            pass
    raise ValueError(f'{label} phai la so nguyen duong')


def find_book(books, code):
    code = normalize_code(code)
    return next((book for book in books if book[0] == code), None)


def inventory_summary(books):
    return len(books), sum(b[2] for b in books), sum(b[2] * b[3] for b in books)


def add_book(books, code, name, quantity, price):
    """Them sach moi sau khi kiem tra toan bo du lieu."""
    code = normalize_code(code)
    name = name.strip()
    if not code:
        raise ValueError('Ma sach khong duoc de trong')
    if find_book(books, code) is not None:
        raise ValueError(f'Ma sach {code} da ton tai')
    if not name:
        raise ValueError('Ten sach khong duoc de trong')
    price = positive_int(price, 'Gia ban')
    quantity = positive_int(quantity)
    books.append([code, name, quantity, price])
    return len(books)


def restock_book(books, code, quantity):
    book = find_book(books, code)
    if book is None:
        raise ValueError(f'Ma sach {normalize_code(code)} khong co trong kho')
    quantity = positive_int(quantity)
    book[2] += quantity
    return book[2]


def sell_book(books, code, quantity):
    book = find_book(books, code)
    if book is None:
        raise ValueError(f'Ma sach {normalize_code(code)} khong co trong kho')
    quantity = positive_int(quantity)
    if quantity > book[2]:
        raise ValueError(f'Khong du sach: con {book[2]} cuon')
    book[2] -= quantity
    return book[2]


def top_books(books, k=3):
    # sorted on dinh va khong thay doi thu tu danh sach goc.
    return sorted(books, key=lambda book: -book[2])[:k]
