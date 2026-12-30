history = []
print(history)

history.append({"name": "Cat" ,"price":50})
print(history)
history.append({"name": "Water" ,"price":10})
print(history)

for item in history:
    print("อ่านได้:", item["name"], item["price"])