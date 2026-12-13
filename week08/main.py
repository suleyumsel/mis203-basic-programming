
# Diğer dosyalardaki sınıfları ve fonksiyonları kullanmak için import ettik.
from cafe import Order, CATEGORIES
from storage import load_menu, save_menu, append_order, load_orders, write_report


# Menüdeki bütün ürünleri göstermek için bu fonksiyonu yazdık.
def show_menu(menu):

    for item in menu.values():
        print(item)


# Yeni sipariş almak için bu fonksiyonu oluşturduk.
def take_order(menu):

    customer = input("Customer name: ").strip()

    # Müşteri isminin boş bırakılmasını engelledik.
    if customer == "":
        print("Customer name cannot be empty.")
        return

    # Önceki siparişleri okuyarak yeni sipariş numarasını belirledik.
    order_id = len(load_orders()) + 1

    # Yeni bir Order nesnesi oluşturduk.
    order = Order(order_id, customer)

    # Müşteri done yazana kadar ürün almaya devam ettik.
    while True:

        code = input("Item code (or done): ").strip().upper()

        # Müşteri siparişini bitirmek isterse döngüyü durdurduk.
        if code == "DONE":
            break

        # Girilen ürün kodunun menüde olup olmadığını kontrol ettik.
        if code not in menu:
            print("Unknown code.")
            continue

        item = menu[code]

        # Kullanıcı sayı yerine harf girerse program çökmesin diye
        # try ve except kullandık.
        try:
            quantity = int(input("Quantity: "))

        except ValueError:
            print("Enter a whole number.")
            continue

        # Miktarın en az 1 olması gerektiğini kontrol ettik.
        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        # Ürünün stok miktarını kontrol ettik.
        if not item.can_sell(quantity):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        # Ürünü siparişe ekledik.
        if order.add(item, quantity):
            print(f"Added: {quantity} x {item.name}")

    # Hiç ürün eklenmediyse siparişi iptal ettik.
    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return

    # Sipariş fişini ekrana yazdırdık.
    print(order.receipt())

    # Siparişi ve güncellenen stokları dosyalara kaydettik.
    append_order(order)
    save_menu(menu)


# Geçmiş siparişleri göstermek için bu fonksiyonu yazdık.
def show_history():

    orders = load_orders()

    # Daha önce sipariş verilmemişse kullanıcıya bilgi verdik.
    if len(orders) == 0:
        print("No orders yet.")
        return

    # Her siparişte toplam kaç ürün olduğunu hesapladık.
    for order_id, customer, items, total in orders:

        quantity = sum(items.values())

        print(f"{order_id} | {customer} | {quantity} items | {total:.2f} TRY")


# Satış raporunu hazırlamak için bu fonksiyonu oluşturduk.
def create_report(menu):

    # Önceki bütün siparişleri dosyadan aldık.
    orders = load_orders()

    order_count = len(orders)
    revenue = 0

    # Her üründen kaç tane satıldığını tutmak için dictionary kullandık.
    sold_items = {}

    # Kategorilere göre satış miktarlarını başlangıçta sıfır yaptık.
    category_sales = {}

    for category in CATEGORIES:
        category_sales[category] = 0

    # Bütün siparişleri tek tek kontrol ettik.
    for order_id, customer, items, total in orders:

        # Sipariş tutarlarını toplayarak toplam geliri bulduk.
        revenue += total

        for code, quantity in items.items():

            # Aynı üründen yapılan satışları topladık.
            if code in sold_items:
                sold_items[code] += quantity
            else:
                sold_items[code] = quantity

            # Ürünün kategorisine göre satış miktarını artırdık.
            if code in menu:
                category = menu[code].category
                category_sales[category] += quantity

    # Sipariş sayısı sıfırsa bölme hatası olmaması için kontrol ettik.
    if order_count > 0:
        average = revenue / order_count
    else:
        average = 0

    # En çok satılan ürünü bulduk.
    if sold_items:

        best_code = max(sold_items, key=sold_items.get)

        if best_code in menu:
            best_name = menu[best_code].name
        else:
            best_name = best_code

        best_seller = f"{best_name} ({sold_items[best_code]})"

    else:
        best_seller = "none"

    # Stok miktarı 5'in altında olan ürünleri listeye ekledik.
    low_stock = []

    for item in menu.values():

        if item.stock < 5:
            low_stock.append(f"{item.name} ({item.stock})")

    # Stoku azalan ürün yoksa none yazdırdık.
    if low_stock:
        low_stock_text = ", ".join(low_stock)
    else:
        low_stock_text = "none"

    # Rapor bilgilerini bir listeye ekledik.
    lines = [
        f"Orders: {order_count}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {average:.2f} TRY",
        f"Best seller: {best_seller}",
        "Items sold by category:"
    ]

    # Her kategorinin satış miktarını rapora ekledik.
    for category, quantity in category_sales.items():
        lines.append(f"  {category}: {quantity}")

    lines.append(f"Low stock: {low_stock_text}")

    # Raporun bütün satırlarını ekrana yazdırdık.
    for line in lines:
        print(line)

    # Aynı raporu txt dosyasına kaydettik.
    write_report(lines)

    print("Report saved to data/report.txt")


# Programın ana fonksiyonunu oluşturduk.
def main():

    # Menü dosyası bulunamazsa program çökmesin diye try except kullandık.
    try:
        menu = load_menu()

    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    # Program açıldığında kaç ürün yüklendiğini gösterdik.
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    # Kullanıcı quit yazana kadar programın çalışmasını sağladık.
    while True:

        print()

        command = input(
            "menu / order / history / report / quit: "
        ).strip().lower()

        # Kullanıcının girdiği komuta göre ilgili fonksiyonu çalıştırdık.
        if command == "menu":
            show_menu(menu)

        elif command == "order":
            take_order(menu)

        elif command == "history":
            show_history()

        elif command == "report":
            create_report(menu)

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


# Bu dosya doğrudan çalıştırıldığında main fonksiyonunu başlattık.
if __name__ == "__main__":
    main()
