class NetflixAccount:

    # Class attributes
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = None
        self.__plan = "Basic"
        self.profiles = []

    # Properties
    @property
    def password(self):
        # Che mật khẩu thật, chỉ trả về chuỗi ẩn
        return "********"

    @password.setter
    def password(self, new_password: str):
        # Bẫy 2: mật khẩu ngắn hơn 6 ký tự
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        # read-only: không có setter, chỉ thay đổi qua upgrade_plan()
        return self.__plan

    # Static method: kiểm tra logic thuần, không cần cls/self
    @staticmethod
    def validate_email(email: str) -> bool:
        return "@" in email and "." in email

    # Class method: cần cls để thay đổi class attribute toàn hệ thống
    @classmethod
    def update_max_profiles(cls, new_limit: int):
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")

    def add_profile(self, profile_name: str):
        # Bẫy 3: vượt giới hạn profile
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        self.profiles.append(profile_name)
        print(f"Đã thêm người xem: {profile_name}")

    def upgrade_plan(self, new_plan: str):
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan not in valid_plans:
            print(f"Gói cước không hợp lệ. Chỉ chấp nhận: {', '.join(valid_plans)}")
            return
        self.__plan = new_plan
        print(f"Nâng cấp thành công. Gói cước hiện tại: {self.__plan}")

    def display_info(self):
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.__plan}")
        print(f"Danh sách người xem: {self.profiles if self.profiles else '(Chưa có)'}")


# Bẫy 4: kiểm tra tài khoản tồn tại trước khi thao tác
def require_account(current_account) -> bool:
    if current_account is None:
        print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
        return False
    return True


def handle_register():
    print("--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
    while True:
        email = input("Nhập email: ").strip()
        # Bẫy 1: email sai định dạng
        if NetflixAccount.validate_email(email):
            break
        print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")

    account = NetflixAccount(email)

    while True:
        password = input("Nhập mật khẩu (tối thiểu 6 ký tự): ")
        try:
            account.password = password
            break
        except ValueError as e:
            print(f"Lỗi: {e}")

    print("Đăng ký thành công!")
    print(f"Email: {account.email}")
    print(f"Gói cước mặc định: {account.plan}")
    return account


def handle_display_info(current_account):
    print("--- THÔNG TIN TÀI KHOẢN ---")
    if not require_account(current_account):
        return
    current_account.display_info()


def handle_add_profile(current_account):
    print("--- THÊM NGƯỜI XEM ---")
    if not require_account(current_account):
        return
    profile_name = input("Nhập tên người xem: ").strip()
    if not profile_name:
        print("Tên người xem không được để trống")
        return
    current_account.add_profile(profile_name)


def handle_upgrade_plan(current_account):
    print("--- NÂNG CẤP GÓI CƯỚC ---")
    if not require_account(current_account):
        return
    print("Các gói cước: 1. Basic  2. Standard  3. Premium")
    choice = input("Nhập tên gói cước mới: ").strip()
    current_account.upgrade_plan(choice)


def handle_update_policy():
    print("--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---")
    print(f"Giới hạn Profile hiện tại: {NetflixAccount.max_profiles}")
    try:
        new_limit = int(input("Nhập giới hạn Profile mới: ").strip())
        if new_limit <= 0:
            print("Giới hạn phải lớn hơn 0")
            return
        NetflixAccount.update_max_profiles(new_limit)
    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ")


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            current_account = handle_register()
        elif choice == "2":
            handle_display_info(current_account)
        elif choice == "3":
            handle_add_profile(current_account)
        elif choice == "4":
            handle_upgrade_plan(current_account)
        elif choice == "5":
            handle_update_policy()
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Netflix!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()
