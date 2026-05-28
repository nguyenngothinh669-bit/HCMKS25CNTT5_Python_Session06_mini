import subprocess
import os

laptop_qty = 0
phone_qty = 0
tablet_qty = 0

def clear_screen():
     if os.name == 'nt': subprocess.run('cls', shell=True)
     else: subprocess.run('clear', shell=True)

while True:

    print("==== Menu ====")
    print("1. Xem báo cáo tồn kho")
    print("2.Nhập kho")
    print("3.Xuất kho")
    print("4.Cảnh báo hàng tồn kho thấp")
    print("5.Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    clear_screen()


    if choice == "1":
        print("\n--- BÁO CÁO TỒN KHO ---")

        print(f"Laptop ({laptop_qty}): ",end="")
        for _ in range (laptop_qty):
            print("*",end="")
        print()

        print(f"Phone ({phone_qty}): ",end="")
        for _ in range (phone_qty):
            print("*",end="")
        print()

        print(f"Tablet ({tablet_qty}): ",end="")
        for _ in range (tablet_qty):
            print("*",end="")
        print()

        input("\nNhấn Enter để quay lại Menu...")
        clear_screen()

    elif choice == "2":
        print("--- Nhập kho ---")
        print("1.Laptop\n2.Phone\n3.Tablet")

        try:
            item_choice = int(input("Chọn mặt hàng muốn nhập (1-3): "))
        except ValueError:
            item_choice = 0

        if item_choice == 1 or item_choice == 2 or item_choice == 3:
            while True:
                try:
                    add_qty = int(input("Nhập số lượng cần thêm: "))
                    if add_qty < 0:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        continue
                    break
                except ValueError:
                    print("Vui lòng nhập một số nguyên!")

            if item_choice == 1:
                laptop_qty += add_qty
                print("Đã nhập", add_qty, "Laptop vào kho.")
            elif item_choice == 2:
                phone_qty += add_qty
                print("Đã nhập", add_qty, "Phone vào kho.")
            elif item_choice == 3:
                tablet_qty += add_qty
                print("Đã nhập", add_qty, "Tablet vào kho.")
        else:
            print("Lựa chọn mặt hàng không hợp lệ! Hủy giao dịch.")

    elif choice == "3":
        print("--- Xuất kho ---")
        print("1.Laptop\n2.Phone\n3.Tablet")

        try:
            item_choice = int(input("Chọn mặt hàng muốn xuất (1-3): "))
        except ValueError:
            item_choice = 0
        if item_choice == 1 or item_choice == 2 or item_choice == 3:
            while True:
                try:
                    sub_qty = int(input("Nhập số lượng cần xuất: "))
                    if sub_qty < 0:
                        print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        continue
                    break
                except ValueError:
                    print("Vui lòng nhập một số nguyên!")

            if item_choice == 1:
                if sub_qty > laptop_qty:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    laptop_qty -= sub_qty
                    print("Đã xuất", sub_qty, "Laptop khỏi kho.")
            elif item_choice == 2:
                if sub_qty > phone_qty:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    phone_qty -= sub_qty
                    print("Đã xuất", sub_qty, "Phone khỏi kho.")
            elif item_choice == 3:
                if sub_qty > tablet_qty:
                    print("Không đủ hàng! Hủy giao dịch.")
                else:
                    tablet_qty -= sub_qty
                    print("Đã xuất", sub_qty, "Tablet khỏi kho.")
        else:
            print("Lựa chọn mặt hàng không hợp lệ! Hủy giao dịch.")

        input("\nNhấn Enter để quay lại Menu...")
        clear_screen()

    elif choice == "4":
        print("--- CẢNH BÁO TỒN KHO THẤP ---")
        has_warning = False

        if laptop_qty < 10:
            print("[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn", laptop_qty, "sản phẩm).")
            has_warning = True
        if phone_qty < 10:
            print("[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn", phone_qty, "sản phẩm).")
            has_warning = True
        if tablet_qty < 10:
            print("[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn", tablet_qty, "sản phẩm).")
            has_warning = True

        if not has_warning:
            print("Tất cả mặt hàng đều có lượng tồn kho an toàn (>= 10).")

        input("\nNhấn Enter để quay lại Menu...")
        clear_screen()

    elif choice == "5":
        print("Thoát chương trình!!")
        break
    else:
        print("Lựa chọn của bạn không đúng. Vui lòng nhập lại chức năng!")