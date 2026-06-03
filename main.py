# Input:
# - Lựa chọn menu (1-5)
# - Mã sản phẩm (str)
# - Tên sản phẩm (str)
# - Giá sản phẩm (str -> int)
# - Số lượng sản phẩm (str -> int)

# Output:
# - Danh sách sản phẩm hiện tại
# - Thông báo thêm sản phẩm thành công
# - Thông báo cập nhật sản phẩm thành công
# - Thông báo xóa sản phẩm thành công
# - Các thông báo lỗi nếu dữ liệu không hợp lệ
# Dùng list để lưu danh sách sản phẩm.

# Mỗi sản phẩm được lưu bằng dictionary gồm:
# product_id, product_name, price, quantity

# Dùng while True để hiển thị menu liên tục.

# Chức năng 1:
# Dùng vòng lặp for để hiển thị toàn bộ sản phẩm.

# Chức năng 2:
# Chuẩn hóa mã sản phẩm bằng strip() và upper().
# Kiểm tra mã sản phẩm có bị trùng hay không.
# Kiểm tra giá và số lượng bằng isdigit().
# Nếu hợp lệ thì dùng append() để thêm sản phẩm.

# Chức năng 3:
# Chuẩn hóa mã sản phẩm.
# Dùng for để tìm sản phẩm.
# Nếu tìm thấy thì cập nhật thông tin.

# Chức năng 4:
# Chuẩn hóa mã sản phẩm.
# Dùng for để tìm sản phẩm.
# Nếu tìm thấy thì dùng remove() để xóa.

# Chức năng 5:
# Dùng break để thoát chương trình.

# Nếu nhập sai menu hoặc dữ liệu không hợp lệ
# thì hiển thị thông báo lỗi.
# Khởi tạo product_list

# WHILE True

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn = 1
#         Hiển thị danh sách sản phẩm

#     Nếu lựa chọn = 2
#         Nhập thông tin sản phẩm
#         Chuẩn hóa mã sản phẩm
#         Kiểm tra trùng mã
#         Kiểm tra giá và số lượng
#         Thêm sản phẩm

#     Nếu lựa chọn = 3
#         Nhập mã sản phẩm
#         Tìm sản phẩm
#         Nếu tìm thấy
#             Cập nhật thông tin
#         Ngược lại
#             Thông báo không tìm thấy

#     Nếu lựa chọn = 4
#         Nhập mã sản phẩm
#         Tìm sản phẩm
#         Nếu tìm thấy
#             Xóa sản phẩm
#         Ngược lại
#             Thông báo không tìm thấy

#     Nếu lựa chọn = 5
#         Thoát chương trình

#     Nếu nhập sai menu
#         Thông báo lỗi

# END WHILE

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    # Hiển thị danh sách
    if choice == 1:
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )

    # Thêm sản phẩm
    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        is_duplicate = False

        for product in product_list:
            if product["product_id"] == product_id:
                is_duplicate = True
                break

        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()

        price = input("Nhập giá sản phẩm: ").strip()

        if not price.isdigit() or int(price) <= 0:
            print("Giá không hợp lệ")
            continue

        quantity = input("Nhập số lượng sản phẩm: ").strip()

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Số lượng không hợp lệ")
            continue

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": int(price),
            "quantity": int(quantity)
        }

        product_list.append(new_product)

        print("Thêm sản phẩm thành công")

    # Cập nhật sản phẩm
    elif choice == 3:
        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                product_name = input(
                    "Nhập tên sản phẩm mới: "
                ).strip()

                price = input(
                    "Nhập giá sản phẩm mới: "
                ).strip()

                if not price.isdigit() or int(price) <= 0:
                    print("Giá không hợp lệ")
                    break

                quantity = input(
                    "Nhập số lượng mới: "
                ).strip()

                if not quantity.isdigit() or int(quantity) <= 0:
                    print("Số lượng không hợp lệ")
                    break

                product["product_name"] = product_name
                product["price"] = int(price)
                product["quantity"] = int(quantity)

                print("Cập nhật sản phẩm thành công")
                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    # Xóa sản phẩm
    elif choice == 4:
        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                product_list.remove(product)
                found = True
                print("Xóa sản phẩm thành công")
                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    # Thoát
    elif choice == 5:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")