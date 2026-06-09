import functools


# ============================================================
# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# ============================================================
#
# Dữ liệu sản phẩm được lưu dưới dạng List of Strings.
# Mỗi sản phẩm là một chuỗi theo định dạng:
# "MãSP-Tên-Giá-ĐánhGiá"
#
# Ví dụ:
# "P01-Tai Nghe Bluetooth-550000-4.5"
#
# Khi cần xử lý dữ liệu, dùng split("-") để tách chuỗi thành list.
# Sau khi tách:
#   index 0: Mã sản phẩm
#   index 1: Tên sản phẩm
#   index 2: Giá sản phẩm
#   index 3: Đánh giá
#
# ------------------------------------------------------------
# Giải thích cơ chế key trong sort()
# ------------------------------------------------------------
#
# list.sort(key=...) không sắp xếp trực tiếp theo chuỗi gốc.
# Thay vào đó, với mỗi phần tử trong list, Python gọi hàm key
# để tạo ra một giá trị đại diện dùng cho việc so sánh.
#
# Ví dụ:
#   product = "P01-Tai Nghe Bluetooth-550000-4.5"
#   key(product) trả về (-4.5, 550000)
#
# Python sẽ sắp xếp theo tuple từ trái sang phải:
#   - So sánh phần tử đầu tiên trước: -rating
#   - Nếu bằng nhau, so sánh phần tử thứ hai: price
#
# Tại sao dùng (-rating, price)?
#   - Python mặc định sort tăng dần.
#   - Muốn rating cao đứng trước thì đổi rating thành số âm.
#     Ví dụ: rating 4.8 -> -4.8 sẽ đứng trước rating 4.5 -> -4.5.
#   - Nếu rating bằng nhau, price được giữ nguyên để giá thấp đứng trước.
#
# Vì vậy tuple (-rating, price) giải quyết được yêu cầu:
#   - Rating giảm dần
#   - Giá tăng dần khi rating bằng nhau
#
# ------------------------------------------------------------
# Giải thích cơ chế accumulator của functools.reduce()
# ------------------------------------------------------------
#
# reduce(function, list) dùng để cộng dồn hoặc gộp nhiều giá trị
# trong một list thành một kết quả duy nhất.
#
# Với danh sách giá:
#   [550000, 250000, 850000]
#
# reduce(lambda acc, price: acc + price, prices) hoạt động như sau:
#   Lần 1: acc = 550000, price = 250000 -> 800000
#   Lần 2: acc = 800000, price = 850000 -> 1650000
#
# acc là biến tích lũy, luôn giữ kết quả tạm thời sau mỗi lần cộng.
#
# ------------------------------------------------------------
# Hàm display_product_labels(products)
# Input:
#   products: list chứa các chuỗi sản phẩm
# Output:
#   None, in tem nhãn sản phẩm ra màn hình
#
# Pseudocode:
# B1: Duyệt từng sản phẩm trong products
# B2: Dùng split("-") để tách thông tin
# B3: Nếu thiếu trường dữ liệu thì bắt IndexError và bỏ qua sản phẩm lỗi
# B4: Kiểm tra giá có phải số không bằng isdigit()
# B5: Tạo dictionary tạm để dùng format_map()
# B6: Dùng f-string để định dạng giá có dấu phẩy
# B7: In tem nhãn sản phẩm
#
# ------------------------------------------------------------
# Hàm get_product_sort_key(product)
# Input:
#   product: chuỗi sản phẩm
# Output:
#   tuple (-rating, price) dùng cho sort key
#
# Pseudocode:
# B1: Tách chuỗi sản phẩm bằng split("-")
# B2: Lấy giá và rating
# B3: Ép giá sang int, rating sang float
# B4: Trả về tuple (-rating, price)
# B5: Nếu dữ liệu lỗi thì trả về tuple lớn để đẩy sản phẩm lỗi xuống cuối
#
# ------------------------------------------------------------
# Hàm sort_products_smart(products)
# Input:
#   products: list chứa các chuỗi sản phẩm
# Output:
#   None, sắp xếp trực tiếp list sản phẩm và in kết quả
#
# Pseudocode:
# B1: Gọi products.sort(key=get_product_sort_key)
# B2: In thông báo sắp xếp thành công
# B3: Duyệt list sau khi sắp xếp và in từng sản phẩm
#
# ------------------------------------------------------------
# Hàm calculate_total_inventory_value(products)
# Input:
#   products: list chứa các chuỗi sản phẩm
# Output:
#   int, tổng giá trị các sản phẩm hợp lệ
#
# Pseudocode:
# B1: Tạo list prices rỗng
# B2: Duyệt từng sản phẩm
# B3: Tách chuỗi bằng split("-")
# B4: Nếu thiếu trường thì bỏ qua sản phẩm lỗi
# B5: Nếu giá không phải số thì bỏ qua sản phẩm lỗi
# B6: Thêm giá dạng int vào prices
# B7: Dùng functools.reduce() để cộng dồn giá
# B8: Trả về tổng giá trị
#
# ------------------------------------------------------------
# Hàm display_total_inventory_value(products)
# Input:
#   products: list chứa các chuỗi sản phẩm
# Output:
#   None, in tổng giá trị kho ra màn hình
#
# Pseudocode:
# B1: Gọi calculate_total_inventory_value(products)
# B2: Nhận tổng giá trị trả về
# B3: In tổng giá trị bằng f-string có dấu phẩy
#
# ------------------------------------------------------------
# Hàm main()
# Input:
#   Không có
# Output:
#   None, chạy menu chính bằng while True
#
# Pseudocode:
# B1: Hiển thị menu
# B2: Nhập lựa chọn từ người dùng
# B3: Dùng match case để gọi hàm tương ứng
# B4: Nếu chọn 4 thì đóng hệ thống
# B5: Nếu nhập sai thì báo lỗi


product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_product_labels(products):
    """
    Function: Display formatted product labels.

    Args:
        products: List of product strings.

    Returns:
        None.
    """
    print("--- DANH SÁCH TEM NHÃN ---")

    for i in range(len(products)):
        try:
            product_detail = products[i].split("-")

            product_id = product_detail[0]
            product_name = product_detail[1]
            product_price = product_detail[2]
            product_rating = product_detail[3]

            if not product_price.isdigit():
                print(f"Bỏ qua sản phẩm {product_id} do giá không hợp lệ")
                continue

            product_data = {
                "id": f"{product_id:<10}",
                "name": f"{product_name:<20}",
                "price": f"{int(product_price):,}",
                "rating": product_rating
            }

            template = "Mã: {id} | Tên: {name} | Giá: {price} VND | Rating: {rating}*"
            print(template.format_map(product_data))

        except IndexError:
            product_id = products[i].split("-")[0]
            print(f"Bỏ qua sản phẩm {product_id} do sai cấu trúc dữ liệu")


def get_product_sort_key(product):
    """
    Function: Create a sort key for smart product sorting.

    Args:
        product: A product string.

    Returns:
        A tuple containing negative rating and price.
    """
    try:
        product_detail = product.split("-")

        product_price = product_detail[2]
        product_rating = product_detail[3]

        if not product_price.isdigit():
            return (999999, 999999999)

        return (-float(product_rating), int(product_price))

    except (IndexError, ValueError):
        return (999999, 999999999)


def sort_products_smart(products):
    """
    Function: Sort products by rating descending and price ascending.

    Args:
        products: List of product strings.

    Returns:
        None.
    """
    print("--- SẮP XẾP SẢN PHẨM ---")

    products.sort(key=get_product_sort_key)

    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i in range(len(products)):
        print(f"{i + 1}. {products[i]}")


def calculate_total_inventory_value(products):
    """
    Function: Calculate total inventory value.

    Args:
        products: List of product strings.

    Returns:
        Total product value as an integer.
    """
    prices = []

    for i in range(len(products)):
        try:
            product_detail = products[i].split("-")

            product_id = product_detail[0]
            product_price = product_detail[2]

            if not product_price.isdigit():
                print(f"Bỏ qua sản phẩm {product_id} do giá không hợp lệ")
                continue

            prices.append(int(product_price))

        except IndexError:
            product_id = products[i].split("-")[0]
            print(f"Bỏ qua sản phẩm {product_id} do sai cấu trúc dữ liệu")

    if len(prices) == 0:
        return 0

    return functools.reduce(lambda accumulator, price: accumulator + price, prices)


def display_total_inventory_value(products):
    """
    Function: Display total inventory value.

    Args:
        products: List of product strings.

    Returns:
        None.
    """
    print("--- TỔNG GIÁ TRỊ KHO ---")

    total_value = calculate_total_inventory_value(products)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")


def main():
    """
    Function: Run the e-commerce analytics menu.

    Args:
        None.

    Returns:
        None.
    """
    while True:
        print("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
""")

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                display_product_labels(product_list)
            case "2":
                sort_products_smart(product_list)
            case "3":
                display_total_inventory_value(product_list)
            case "4":
                print("Đóng hệ thống E-Commerce Analytics.")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")


if __name__ == "__main__":
    main()
