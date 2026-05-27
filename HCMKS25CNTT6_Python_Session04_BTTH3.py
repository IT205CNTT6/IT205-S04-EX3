max_value = None
min_value = None

total_quantity = int(input("Nhập số lượng hóa đơn trong ca: "))
for i in range (1, total_quantity + 1):
    value = float(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    if  max_value is None or value > max_value:
        max_value = value
    if min_value is None or value < min_value :
        min_value = value

print(f"Hóa đơn có giá trị cao nhất: {max_value}")
print(f"Hóa đơn có giá trị thấp nhất : {min_value}")

