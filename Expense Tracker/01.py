money = float(input("ใส่จำนวนเงินของคุณที่มี: "))

hitory = []

while True:
    print("1.บันทึกรายการ")
    print("2.เช็คยอดเงิน")
    print("3.ดูประวัติการซื้อ")
    print("4.exit")

    select = int(input("โปรดเลือกรายการ:"))

    if select == 4:
        break
    elif select == 1:
        name = input("รายการ: ")
        price = float(input("ราคา: "))

        amout = money - price

        if money >= price:
            money = amout
            print(f"จ่ายค่า: {name} {price:.2f} บาท")
            print(f"คงเหลือ: {money:.2f}  บาท")

            hitory.append({"name":name,"price":price })

        else:
            print("ยอดเงินคุณไม่พอ")

    elif select == 3:
        for item in hitory:
            print("รายการ:" , item["name"],item["price"])

    elif select == 2:
        print(f"ยอดเงินคงเหลือ: {money:.2f} บาท")

    