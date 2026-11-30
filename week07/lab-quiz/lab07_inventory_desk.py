
# Ürünleri saklamak için bir dictionary oluşturuyoruz.
# Her ürünün kodu, adı, fiyatı ve stok miktarı.
products = {
    "P001": {"name": "Pen", "price": 20, "stock": 50},
    "P002": {"name": "Notebook", "price": 100, "stock": 30},
    "P003": {"name": "Eraser", "price": 10, "stock": 20}
}
# Stoktaki ürünleri göstermek için fonksiyon oluşturuyoruz.
def show_stock():


    for code, product in products.items():
        print(code, product["name"],
              "Price:", product["price"],
              "Stock:", product["stock"])


# Ürün satmak için fonksiyon oluşturduk  
def sell_items():

    # Kullanıcıdan ürün kodunu aldık.
    code = input("Enter product code: ")
    if code in products:
        quantity = int(input("Enter quantity: "))
        if quantity > 0 and quantity <= products[code]["stock"]:
            products[code]["stock"] -= quantity
            print("Sale successful.")
        else:
            print("Invalid quantity or insufficient stock.")
    else:
        print("Product not found.")
# Stok miktarını artırmak için fonksiyon oluşturduk.
def restock_items():
    code = input("Enter product code: ")
    if code in products:
        quantity = int(input("Enter quantity: "))
        if quantity > 0:
            products[code]["stock"] += quantity
            print("Stock updated.")
        else:
            print("Invalid quantity.")
    else:
        print("Product not found.")
def print_report():
    total_stock = 0
    total_value = 0
    # For döngüsü ile bütün ürünleri dolaşıyoruz.
    for product in products.values():
        total_stock += product["stock"]
        total_value += product["price"] * product["stock"]
    print("Total stock:", total_stock)
    print("Total inventory value:", total_value, "TL")

# Menünün sürekli çalışması için while döngüsü kullandık.
while True:
    print("\n--- Inventory Desk ---")
    print("1. Show stock")
    print("2. Sell items")
    print("3. Restock items")
    print("4. Print report")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        show_stock()
    elif choice == "2":
        sell_items()
    elif choice == "3":
        restock_items()
    elif choice == "4":
        print_report()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
