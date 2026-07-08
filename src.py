with open ("products.txt", "w") as file:
    file.write("Laptop - 15 - 55000\n")
    file.write("Mouse - 120 - 500\n")
    file.write("Keyboard - 60 - 1200\n")
    file.write("Monitor - 25 - 9000\n")
    file.write("Printer - 10 - 15000")
with open ("products.txt", "r") as file:
    data = file.read()   
productsdata = data.split("\n") 

Product_Name = []
Stock_Quantity = []
Price = []

for productsdata in productsdata:
    parts = productsdata.split("-")
    name = parts[0].strip()
    Product_Name.append(name)
    quantity = int(parts[1].strip())
    Stock_Quantity.append(quantity)
    cost = int(parts[2].strip())
    Price.append(cost)
print(Product_Name)       
print(Stock_Quantity)
print(Price)
search = input("Enter Product Name: ").strip().lower()
found = False
for i in range(len(Product_Name)):
  
 if search == Product_Name[i].lower():
  found = True
  print("product Found")
  print("=" * 35)
  print("Product Details")
  print("=" * 35)
  print(f"Product : {Product_Name[i]}")
  print(f"Stock   : {Stock_Quantity[i]}")
  print(f"Price   : ₹{Price[i]}")
  break
if found == False:
    print("Product Not Found") 
Inventory_value = []
for  i in range(len(Product_Name)):
    value = (Stock_Quantity[i]*Price[i])
    Inventory_value.append(value)
print(f"{'Product':<15}{'Stock':<10}{'Price':<10}{'Value':<15}")
print("-"*40)
for i in range(len(Product_Name)):
   print(f"{Product_Name[i]:<15}{Stock_Quantity[i]:<10}{Price[i]:<12}{Inventory_value[i]:<15}")
print("-"*40)
total = sum(Inventory_value)
print(f"Total Inventory Value: ₹{total:,}")   
with open("report.txt", "w", encoding="utf-8") as file:
 
    file.write("=" * 55 + "\n")
    file.write("Inventory Management Report\n")
    file.write("=" * 55 + "\n")
    file.write(f"{'Product':<15}{'Stock':<10}{'Price':<12}{'Value':<15}\n")
    for i in range(len(Product_Name)):  
     file.write(f"{Product_Name[i]:<15}"f"{Stock_Quantity[i]:<10}"f"{Price[i]:<12}"f"{Inventory_value[i]:<15}\n")
    file.write("-" * 55 + "\n")
    file.write(f"Total Inventory Value : ₹{total:,}") 