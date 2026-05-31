cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n============ SHOPEE CART MANAGEMENT SYSTEM ============")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    choice = input("Mời bạn chọn chức năng (1-5): ")
        
    match choice:
            
        case "1":
            print("\n___CHI TIẾT ĐƠN HÀNG___")
            print(f"{'STT':<4} | {'Mã SP':<6} | {'Tên Sản Phẩm':<25} | {'SL':<4} | {'Đơn Giá':<10} | {'Thành Tiền'}")
            print("-" * 75)
            
            total_quantity = 0
            total_price = 0
            
            for index, item in enumerate(cart_items, start = 1):
                item_total = item[2] * item[3] 
                total_quantity += item[2]
                total_price += item_total
                
                print(f"{index:<4} | {item[0]:<6} | {item[1]:<25} | {item[2]:<4} | {item[3]:<10} | {item_total}")
            
            print(f"Tổng số lượng sản phẩm: {total_quantity}")
            print(f"Tổng tiền cần thanh toán: {total_price} VNĐ")
            
        case "2":
            ma = input("Nhập mã sản phẩm: ").upper()
            tim_thay = False
            
            for item in cart_items:
                if item[0] == ma:
                    tim_thay = True
                    sl_them = int(input("Nhập số lượng muốn cộng dồn: "))
                    
                    # Bẫy 1: Số lượng <= 0
                    if sl_them <= 0:
                        print("[Lỗi] Số lượng phải lớn hơn 0!")
                    else:
                        item[2] += sl_them
                        print("Đã cộng dồn thành công!")
                    break
                    
            if tim_thay == False:
                ten = input("Nhập tên sản phẩm mới: ")
                sl = int(input("Nhập số lượng: "))
                gia = int(input("Nhập đơn giá: "))
                
                # Bẫy 1: Số lượng <= 0 hoặc Giá < 0
                if sl <= 0 or gia < 0:
                    print("[Lỗi] Số lượng hoặc đơn giá không hợp lệ!")
                else:
                    cart_items.append([ma, ten, sl, gia])
                    print("Thêm mới thành công!")
                    
        case "3":
            ma = input("Nhập mã sản phẩm cần cập nhật: ").upper()
            tim_thay = False
            
            for item in cart_items:
                if item[0] == ma:
                    tim_thay = True
                    sl_moi = int(input("Nhập số lượng mới: "))
                    
                    if sl_moi <= 0:
                        print("[Lỗi] Số lượng phải lớn hơn 0!")
                    else:
                        item[2] = sl_moi
                        print("Cập nhật thành công!")
                    break
                    
            # Bẫy 2: Không tìm thấy sản phẩm
            if tim_thay == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
                
        case "4":
            ma = input("Nhập mã sản phẩm cần xóa: ").upper()
            tim_thay = False
            
            for item in cart_items:
                if item[0] == ma:
                    tim_thay = True
                    cart_items.remove(item)
                    print("Đã xóa sản phẩm khỏi giỏ hàng.")
                    break
                    
            if tim_thay == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
                
        case "5":
            print("Đã thoát chương trình!")
            break
        
        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5!")