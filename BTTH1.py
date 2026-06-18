import sys

current_account = None


class Account:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name, balance=0):
        self.account_number = account_number
        self.__account_name = ""
        self.account_name = account_name
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        self.__account_name = " ".join(new_name.strip().split()).upper()

    @staticmethod
    def validate_account_number(account_number):
        clean_number = account_number.strip()
        if len(clean_number) != 10 or not clean_number.isdigit():
            return False
        return True

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Lỗi: Số tiền nạp phải lớn hơn 0!")
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        total_deduct = amount + Account.transaction_fee
        if amount <= 0:
            print("Lỗi: Số tiền rút phải lớn hơn 0!")
            return False
        if total_deduct > self.__balance:
            print("Lỗi: Số dư tài khoản không đủ để thực hiện giao dịch!")
            return False
        self.__balance -= total_deduct
        return True

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {Account.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,.0f} VNĐ")


def menu():
    print("""
        ===== VIETCOMBANK DIGIBANK SIMULATOR =====
        1. Mở tài khoản mới
        2. Xem thông tin tài khoản
        3. Giao dịch Nạp / Rút tiền
        4. Cập nhật Tên chủ tài khoản
        5. Đổi phí giao dịch hệ thống
        6. Thoát chương trình
        ==========================================
    """)


def create_acc():
    global current_account
    print("--- MỞ TÀI KHOẢN MỚI ---")
    id_number = input("Nhập số tài khoản 10 chữ số: ").strip()

    if not Account.validate_account_number(id_number):
        print("Lỗi: Số tài khoản không hợp lệ! Phải bao gồm đúng 10 chữ số.")
        return

    cardholder = input("Nhập tên chủ tài khoản: ").strip()
    if not cardholder:
        print("Lỗi: Tên chủ tài khoản không được để trống!")
        return

    current_account = Account(id_number, cardholder)
    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {current_account.account_number}")
    print(f"Tên chủ tài khoản: {current_account.account_name}")


def handle_transaction():
    if current_account is None:
        print("Vui lòng mở tài khoản (Chức năng 1) trước")
        return

    print("--- GIAO DỊCH TÀI KHOẢN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    sub_choice = input("Chọn loại giao dịch (1-2): ").strip()

    try:
        amount = float(input("Nhập số tiền giao dịch: "))
    except ValueError:
        print("Lỗi: Số tiền nhập vào không hợp lệ!")
        return

    if sub_choice == "1":
        if current_account.deposit(amount):
            print(f"Nạp tiền thành công! Số dư hiện tại: {current_account.balance:,.0f} VNĐ")
    elif sub_choice == "2":
        if current_account.withdraw(amount):
            print(f"Rút tiền thành công! (Phí: {Account.transaction_fee:,} VNĐ)")
            print(f"Số dư hiện tại: {current_account.balance:,.0f} VNĐ")
    else:
        print("Lựa chọn giao dịch không hợp lệ!")


def handle_update_name():
    if current_account is None:
        print("Vui lòng mở tài khoản (Chức năng 1) trước")
        return

    print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ").strip()
    if not new_name:
        print("Lỗi: Tên không được để trống!")
        return

    current_account.account_name = new_name
    print(f"Cập nhật thành công! Tên mới hệ thống: {current_account.account_name}")


def handle_update_fee():
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Mức phí hiện tại: {Account.transaction_fee:,} VNĐ")
    try:
        new_fee = int(input("Nhập mức phí mới: "))
        if new_fee < 0:
            print("Lỗi: Phí giao dịch không được âm!")
            return
    except ValueError:
        print("Lỗi: Định dạng phí mới không hợp lệ!")
        return

    Account.update_transaction_fee(new_fee)
    print(f"Cập nhật thành công! Mức phí hệ thống mới: {Account.transaction_fee:,} VNĐ")


while True:
    menu()
    choice = input("Chọn chức năng (1-6): ").strip()

    if choice == "1":
        create_acc()
    elif choice == "2":
        if current_account is None:
            print("Vui lòng mở tài khoản (Chức năng 1) trước")
        else:
            current_account.display_info()
    elif choice == "3":
        handle_transaction()
    elif choice == "4":
        handle_update_name()
    elif choice == "5":
        handle_update_fee()
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng dịch vụ Vietcombank Digibank!")
        sys.exit(0)
    else:
        print("Chức năng không hợp lệ, vui lòng nhập lại số từ 1 đến 6.")