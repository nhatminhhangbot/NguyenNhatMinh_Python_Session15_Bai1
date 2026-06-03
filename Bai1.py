# Biến global: inventory_stock, total_revenue
# Biến local:
#   + Hàm add_stock(amount): amount
#   + Hàm calculate_final_price(quantity, price): quantity, price, subtotal, discount, vat, final_total
#   + Hàm process_sale(quantity, final_total): quantity, final_total

inventory_stock = 100
total_revenue = 0.0

def is_valid_number(number_input):
    normalization_number_input = number_input.replace(".", "", 1)
    if not normalization_number_input.isdigit():
        return False
    
    if float(number_input) <= 0:
        return False
    
    return True

def add_stock(amount):
    """
    Tham số đầu vào: amount
    Giá trị trả về: Không có
    """
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def calculate_final_price(quantity, price):
    """
    Tham số đầu vào: quantity, price
    Giá trị trả về: Tổng thanh toán (final_total)
    """
    subtotal = quantity * price
    if subtotal >= 1000:
        discount = subtotal * 0.1
        after_discount = subtotal * 0.9
    else:
        discount = 0.0
        after_discount = subtotal

    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("\n-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")

    return final_total

def process_sale(quantity, final_total):
    global inventory_stock, total_revenue
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
    else:
        inventory_stock -= quantity
        total_revenue += final_total
        print("Đã bán thành công!")

def print_report():
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def main():
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("\n--- NHẬP HÀNG ---")
            raw_amount = input("Nhập số lượng sản phẩm muốn thêm: ").strip()
            if not raw_amount.isdigit() or int(raw_amount) <= 0:
                print("Dữ liệu nhập vào phải là số nguyên lớn hơn 0.")
                continue

            amount = int(raw_amount)
            add_stock(amount)
        elif choice == "2":
            print("\n--- BÁN HÀNG ---")
            raw_quantity = input("Nhập số lượng mua: ").strip()
            raw_price = input("Nhập đơn giá ($): ").strip()
            if not raw_quantity.isdigit() or int(raw_quantity) <= 0:
                print("Dữ liệu nhập vào phải là số nguyên lớn hơn 0.")
                continue

            if not is_valid_number(raw_price):
                print("Dữ liệu nhập vào phải là số lớn hơn 0.")
                continue

            quantity = int(raw_quantity)
            price = float(raw_price)

            final_bill = calculate_final_price(quantity, price)
            process_sale(quantity, final_bill)
        elif choice == "3":
            print_report()
        elif choice == "4":
            print("Đã thoát chương trình. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4!")

if __name__ == "__main__":
    main()