# 1.ถามเรื่องเงินในกระเป๋า
import json

try:
    with open("money.json","r",encoding="utf-8") as f:
        data = json.load(f)
        pocket_money = data["money"]
        history = data["History"]
except FileNotFoundError:
    pocket_money = float(input("My Money: "))
    history = []

while True:
    print("1. บันทึกรายจ่าย")
    print("2. ดูเงินคงเหลือ")
    print("3. ดูรายการ")
    print("4. ออก")
    select = input("Select: ")

    if select == "4":
        data = {"money": pocket_money , "History": history }

        with open("money.json", "w",encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        break
    
    elif select == "1":
        askname = input("Name: ")

        try :
            price = float(input("Price: "))
        except ValueError:
            print("กรุณาระบุเป็นตัวเลข")
            continue

        balance = pocket_money - price

        if pocket_money >= price:
            pocket_money = balance
            print(f"จ่ายค่า {askname} {price:.2f} Baht")
            print(f"เงินเหลือ {balance:.2f} Baht")

            history.append ({"name" : askname ,"price": price })
        else:
            print("ยอดเงินคุณไม่พอ")

    elif    select == "3":
        total = 0

        for item in history:
            print("รายการ:",item["name"],item["price"])
            total = total + item["price"]

        print(f"รวมรายจ่าย {total:.2f} Baht")

    elif select == "2":
        print(f"ยอดเงินคุณ {pocket_money:.2f} Baht")

    else:
        print("ไม่มีรายการที่เลือก")
