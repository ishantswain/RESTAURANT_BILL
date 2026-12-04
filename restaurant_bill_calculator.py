import math
items = []
quantities = []
prices = []

print(format("-","-<10"), "ENTER RESTAURANT ORDER",format("-","->10"))

while True:
    item_name = input("ENTER ITEM NAME (OR TYPE 'done' TO FINISH): ")

    if item_name.lower()=="done":
        break

    qty = int(input("ENTER QUANTITY: "))
    price = float(input("ENTER PRICE PER ITEM: ₹"))

    items.append(item_name)
    quantities.append(qty)
    prices.append(price)
    print()

subtotal = 0
for i in range(len(items)):
    subtotal = subtotal + (quantities[i] * prices[i])

cgst = subtotal *0.025
sgst = subtotal *0.025
total = subtotal + cgst + sgst

print(format("-","30"))
print("TOTAL QTY: ", len(quantities))
print("SUB TOTAL: ", total)
print("CGST@2.5%: ", format(cgst,".2f"))
print("SGST@2.5%: ", format(sgst,".2f"))
print("==========================================")
print("GRAND TOTAL: ₹",format(subtotal, ".2f"))
print("==========================================")

