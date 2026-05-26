hashtag_list = []

username = ""
video_title = ""
video_description = ""


def normalize_username(name):
    name = name.strip().lower()

    if not name.startswith("@"):
        name = "@" + name

    return name


def validate_hashtag(hashtag):

    hashtag = hashtag.strip()

    if hashtag == "":
        return False, "Hashtag không được rỗng"

    if not hashtag.startswith("#"):
        return False, "Hashtag phải bắt đầu bằng ký tự #"

    if len(hashtag) < 2:
        return False, "Hashtag phải có ít nhất 2 ký tự"

    if " " in hashtag:
        return False, "Hashtag không được chứa khoảng trắng"

    for char in hashtag[1:]:
        if not (char.isalnum() or char == "_"):
            return False, "Hashtag chứa ký tự không hợp lệ"

    return True, "Hashtag hợp lệ"


while True:

    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và thống kê")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag")
    print("4. Tìm kiếm và thay thế")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice == 1:

        username = input("Nhập tên tài khoản: ")
        video_title = input("Nhập tiêu đề video: ")
        video_description = input("Nhập mô tả video: ")
        hashtags = input("Nhập hashtag (cách nhau dấu phẩy): ")

        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        if video_description.strip() == "":
            print("Mô tả video không được rỗng")
            continue

        username = username.strip()

        video_title = video_title.strip().title()

        video_description = video_description.strip()

        hashtag_list = [
            tag.strip()
            for tag in hashtags.split(",")
            if tag.strip() != ""
        ]

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print("Tên tài khoản:", username)

        print("Tiêu đề:", video_title)

        print("Mô tả:", video_description)

        print("Độ dài mô tả:", len(video_description))

        print(
            "Số lượng từ:",
            len(video_description.split())
        )

        print("Danh sách hashtag:", hashtag_list)

        print("Số lượng hashtag:", len(hashtag_list))

        print(
            "Mô tả chữ thường:",
            video_description.lower()
        )

        print(
            "Mô tả chữ hoa:",
            video_description.upper()
        )

    elif choice == 2:

        if username == "":
            print("Chưa có dữ liệu tài khoản")
            continue

        print("Tên tài khoản ban đầu:", username)

        normalized = normalize_username(username)

        print("Tên tài khoản chuẩn hóa:", normalized)

    elif choice == 3:

        hashtag = input("Nhập hashtag: ")

        valid, message = validate_hashtag(hashtag)

        print(message)

        if valid:
            hashtag_list.append(hashtag)

            print("Danh sách hashtag hiện tại:")
            print(hashtag_list)

    elif choice == 4:

        if video_description == "":
            print("Chưa có mô tả video")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ")

        new_keyword = input("Nhập từ khóa thay thế: ")

        count = video_description.count(old_keyword)

        if count > 0:

            updated_description = video_description.replace(
                old_keyword,
                new_keyword
            )

            print("Mô tả sau thay thế:")
            print(updated_description)

            print(
                "Số lần xuất hiện:",
                count
            )

        else:
            print("Không tìm thấy từ khóa")

    elif choice == 5:

        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")