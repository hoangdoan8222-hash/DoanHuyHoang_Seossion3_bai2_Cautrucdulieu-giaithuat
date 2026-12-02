from kho_sach import (make_books, normalize_code, format_money, find_book,
                      inventory_summary, add_book, restock_book, sell_book,
                      top_books)


def show_menu():
    print('\n===== FAHASA NGUYEN HUE - QUAN LY KHO SACH =====')
    print('1. Xem kho sach\n2. Nhap sach\n3. Ban sach\n4. Top 3 sach ton nhieu nhat\n5. Thoat')


def show_books(books):
    for index, (code, name, quantity, price) in enumerate(books, 1):
        print(f'{index}. {code} | {name} | ton {quantity} | {format_money(price)}')


def main():
    books = make_books()
    while True:
        show_menu()
        try:
            choice = input('Chon chuc nang (1-5): ').strip()
            if choice == '1':
                show_books(books)
                titles, quantity, value = inventory_summary(books)
                print(f'Tong: {titles} dau sach, {quantity} cuon, tri gia {format_money(value)}')
            elif choice == '2':
                code = normalize_code(input('Ma sach: '))
                if not code:
                    raise ValueError('Ma sach khong duoc de trong')
                book = find_book(books, code)
                if book is not None:
                    print(f'Ma da co: {book[1]} (ton {book[2]}).')
                    quantity = input('So luong nhap them: ')
                    remaining = restock_book(books, code, quantity)
                    print(f'Da cong them sach. Ton moi: {remaining}.')
                else:
                    name = input('Ten sach: ')
                    price = input('Gia ban (dong): ')
                    quantity = input('So luong nhap: ')
                    count = add_book(books, code, name, quantity, price)
                    print(f'Da them sach moi {code}. Kho co {count} dau sach.')
            elif choice == '3':
                code = normalize_code(input('Ma sach: '))
                quantity = input('So luong ban: ')
                remaining = sell_book(books, code, quantity)
                print(f'Da ban sach. Con lai: {remaining} cuon.')
            elif choice == '4':
                print('Top 3 sach ton nhieu nhat:')
                show_books(top_books(books))
            elif choice == '5':
                print('Da dong so kho. Hen gap lai!')
                break
            else:
                print('Lua chon khong hop le, vui long nhap so tu 1 den 5.')
        except ValueError as error:
            print(f'Loi: {error}')
        except (EOFError, KeyboardInterrupt):
            print('\nDa dong so kho. Hen gap lai!')
            break


if __name__ == '__main__':
    main()
