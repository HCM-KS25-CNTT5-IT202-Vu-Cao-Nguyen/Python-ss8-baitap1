username = ""
title = ""
description = ""
hashtags = ""

while True:

    print("\n========== TIKTOK CONTENT MODERATION ==========")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    match int(choice):

        case 1:

            username = input("Nhập tên tài khoản: ")

            if username.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue

            title = input("Nhập tiêu đề video: ")

            description = input("Nhập mô tả video: ")

            if description.strip() == "":
                print("Mô tả video không được rỗng")
                continue

            hashtags = input(
                "Nhập danh sách hashtag (cách nhau bởi dấu phẩy): "
            )

            username_clean = username.strip()
            title_clean = title.strip().title()
            description_clean = description.strip()

            hashtag_list = hashtags.split(",")

            hashtag_count = 0
            hashtag_result = ""

            for hashtag in hashtag_list:

                hashtag = hashtag.strip()

                if hashtag != "":

                    hashtag_count += 1

                    if hashtag_result == "":
                        hashtag_result = hashtag
                    else:
                        hashtag_result += ", " + hashtag

            print("\n========== BÁO CÁO ==========")
            print("Tên tài khoản:", username_clean)
            print("Tiêu đề:", title_clean)
            print("Mô tả:", description_clean)
            print("Độ dài mô tả:", len(description_clean))
            print("Số lượng từ:", len(description_clean.split()))
            print("Danh sách hashtag:", hashtag_result)
            print("Số lượng hashtag:", hashtag_count)
            print("Mô tả chữ thường:", description_clean.lower())
            print("Mô tả chữ hoa:", description_clean.upper())

        case 2:

            if username.strip() == "":
                print("Chưa có dữ liệu tài khoản")
                continue

            username_clean = username.strip().lower()

            if not username_clean.startswith("@"):
                username_clean = "@" + username_clean

            print("Tên tài khoản ban đầu:", username)
            print("Tên tài khoản sau chuẩn hóa:", username_clean)

        case 3:

            hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

            if hashtag == "":
                print("Hashtag không được rỗng")

            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")

            elif hashtag[0] != "#":
                print("Hashtag phải bắt đầu bằng ký tự #")

            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")

            else:

                valid = True

                for char in hashtag[1:]:

                    if not (
                        char.isalpha()
                        or char.isdigit()
                        or char == "_"
                    ):
                        valid = False
                        break

                if valid:
                    print("Hashtag hợp lệ")

                    if hashtags == "":
                        hashtags = hashtag
                    else:
                        hashtags += "," + hashtag

                    print("Đã thêm hashtag vào danh sách hiện tại")

                else:
                    print(
                        "Hashtag chỉ được chứa chữ cái, chữ số hoặc dấu gạch dưới"
                    )

        case 4:

            if description.strip() == "":
                print("Chưa có mô tả video")
                continue

            keyword = input("Nhập từ khóa cần tìm: ")
            replacement = input("Nhập từ khóa thay thế: ")

            count = description.count(keyword)

            if count == 0:
                print("Không tìm thấy từ khóa trong mô tả")

            else:

                description = description.replace(
                    keyword,
                    replacement
                )

                print("Số lần xuất hiện:", count)
                print("Mô tả sau khi thay thế:")
                print(description)

        case 5:

            print("Thoát chương trình")
            break

        case _:

            print("Lựa chọn không hợp lệ")