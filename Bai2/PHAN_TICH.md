# Phan tich he thong Fahasa Stock CLI

## 1. Du lieu
Kho la danh sach cac list con `[ma, ten, ton, gia]`. Ma duoc chuan hoa bang cach bo khoang trang hai dau va chuyen thanh chu hoa. So ton co the bang 0 sau khi ban het; so luong giao dich va gia nhap moi phai la so nguyen duong.

## 2. Input / Output

| Chuc nang | Input | Output khi hop le | Khi loi |
|---|---|---|---|
| Xem kho | Danh sach kho | Cac dong sach, so dau sach, tong so cuon, tong gia tri | Kho rong: tong bang 0 |
| Nhap sach | Ma, so luong; neu ma moi can ten va gia | Cong ton hoac them dong moi | Ma/ten trong, ma trung khi goi add_book, so luong hoac gia khong hop le: bao loi, khong doi kho |
| Ban sach | Ma, so luong | Tru ton va tra so con lai | Ma khong co, so luong sai hoac vuot ton: bao loi, khong doi kho |
| Top 3 | Danh sach kho | Toi da 3 dau sach theo ton giam dan, hoa thi giu thu tu ban dau | Kho it hon 3 sach: tra tat ca; kho rong: tra danh sach rong |
| Thoat | Lua chon 5 | Da dong so kho. Hen gap lai! | Menu khac 1–5: thong bao khong hop le roi hoi lai |

Cac gia tri 0, -2, 2.5, abc va chuoi rong deu khong hop le doi voi so luong va gia ban. Ban dung so ton cho ket qua ton bang 0, khong xoa dau sach.

## 3. Luong chuong trinh
1. Tao ban sao du lieu mau bang make_books.
2. In menu va doc lua chon.
3. Neu chon 1: duyet va hien thi kho; tinh tong so cuon va tong tich ton nhan gia.
4. Neu chon 2: tim ma; neu ton tai thi cong so luong hop le, neu chua co thi kiem tra toan bo thong tin roi them.
5. Neu chon 3: tim ma, kiem tra so luong va so ton roi tru.
6. Neu chon 4: tao danh sach da sap xep on dinh va lay ba phan tu dau.
7. Neu chon 5: thong bao va ket thuc. Neu loi du lieu: in loi va quay lai menu.

## 4. Do phuc tap
Goi n la so dau sach, gia su phep toan va so sanh tren moi ban ghi co chi phi hang so.

| Chuc nang | Thoi gian xau nhat | Bo nho phu |
|---|---|---|
| Xem kho | O(n) | O(1) |
| Nhap sach | O(n) do tim ma tuyen tinh | O(1), khong tinh du lieu moi luu vao kho |
| Ban sach | O(n) do tim ma tuyen tinh | O(1) |
| Top 3 | O(n log n) | O(n) |

Khong dung books.sort() vi phuong thuc nay doi thu tu kho goc. Dung sorted() voi khoa la so ton am: sach ton nhieu dung truoc; thuat toan sap xep on dinh giu thu tu tuong doi cua cac sach co cung so ton. Danh sach moi chua n tham chieu, can O(n) bo nho phu; cat ba phan tu dau can O(1) bo nho bo sung. Khong sua cac ban ghi trong thao tac nay.

## 5. Kiem thu
Chay `python kiem_tra.py`. Bo kiem thu di kem la bo kiem thu tu xay dung, khong phai ban chinh thuc cua giang vien.
