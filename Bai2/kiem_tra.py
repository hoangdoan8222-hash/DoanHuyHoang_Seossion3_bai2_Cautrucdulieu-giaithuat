"""Bo kiem thu tu xay dung tu de bai, khong phai bo goc cua giang vien."""
import subprocess
import sys
import unittest
from pathlib import Path
from kho_sach import *


class TestKhoSach(unittest.TestCase):
    def setUp(self):
        self.books = make_books()

    def test_1_summary(self):
        self.assertEqual(inventory_summary(self.books), (5, 74, 6867000))
        self.books[0][2] = 0
        self.assertEqual(make_books()[0][2], 12)

    def test_2_restock(self):
        self.assertEqual(restock_book(self.books, ' fb005 ', '6'), 10)
        self.assertEqual(len(self.books), 5)

    def test_3_add(self):
        self.assertEqual(add_book(self.books, 'fb006', 'Hai So Phan', 20, 135000), 6)
        self.assertEqual(self.books[-1], ['FB006', 'Hai So Phan', 20, 135000])
        for code, name in [('', 'A'), ('FB001', 'A'), ('FB007', '')]:
            with self.assertRaises(ValueError):
                add_book(self.books, code, name, 1, 1)
        self.assertEqual(len(self.books), 6)

    def test_4_sell(self):
        self.assertEqual(sell_book(self.books, 'FB005', 4), 0)
        for code, quantity in [('FB005', 1), ('FB999', 1)]:
            with self.assertRaises(ValueError):
                sell_book(self.books, code, quantity)
        self.assertEqual(self.books[-1][2], 0)

    def test_5_invalid_numbers(self):
        original = make_books()
        for value in ['0', '-2', '2.5', 'abc', '', 2.5, True]:
            for action in [lambda: restock_book(self.books, 'FB001', value),
                           lambda: sell_book(self.books, 'FB001', value),
                           lambda: add_book(self.books, 'FB006', 'A', value, 1),
                           lambda: add_book(self.books, 'FB006', 'A', 1, value)]:
                with self.assertRaises(ValueError):
                    action()
                self.assertEqual(self.books, original)

    def test_6_top(self):
        self.assertEqual([b[0] for b in top_books(self.books)], ['FB002', 'FB004', 'FB001'])
        self.assertEqual(self.books, make_books())

    def test_7_cli(self):
        data = '\n'.join(['1','4','2','fb005','6','2','FB006','Hai So Phan','135000','20',
                          '2','FB001','0','2','FB007','A','abc','2','3','FB999','1',
                          '3','FB005','11','3','FB005','10','9','5',''])
        result = subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))],
                                input=data, text=True, encoding='utf-8', capture_output=True, timeout=10,
                                env={**__import__('os').environ, 'PYTHONIOENCODING':'utf-8'})
        self.assertEqual(result.returncode, 0, result.stderr)
        for message in ['Tong: 5 dau sach, 74 cuon', 'Da cong them sach. Ton moi: 10.',
                        'Da them sach moi FB006. Kho co 6 dau sach.',
                        'Loi: So luong phai la so nguyen duong', 'Loi: Gia ban phai la so nguyen duong',
                        'Loi: Ma sach FB999 khong co trong kho', 'Loi: Khong du sach: con 10 cuon',
                        'Con lai: 0 cuon.', 'Lua chon khong hop le, vui long nhap so tu 1 den 5.',
                        'Da dong so kho. Hen gap lai!']:
            self.assertIn(message, result.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
