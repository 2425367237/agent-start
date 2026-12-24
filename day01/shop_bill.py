product = input("商品名：").strip()
price = float(input("单价(元):"))
quantity = int(input("数量:"))

total=price*quantity

print(f"商品{product}")
print(f"单价：{price:.2f}元*{quantity}={total:.2f}元")
print(type(price), type(quantity), type(total))