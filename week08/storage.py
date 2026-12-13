
# Dosya yollarını kullanabilmek için Path'i ekledik.
from pathlib import Path

# cafe.py dosyasındaki sınıfı ve kategorileri kullanmak için import ettik.
from cafe import MenuItem, CATEGORIES


# Program farklı bir klasörden çalıştırılsa bile
# data klasörünü bulabilmesi için bu yolu oluşturduk.
DATA = Path(__file__).resolve().parent / "data"


# Menü dosyasındaki ürünleri okumak için bu fonksiyonu yazdık.
def load_menu():

    # Ürünleri kodlarına göre tutmak için dictionary kullandık.
    menu = {}

    with open(DATA / "menu.txt", "r", encoding="utf-8") as file:

        # Satır numarasını da alabilmek için enumerate kullandık.
        for number, line in enumerate(file, start=1):

            line = line.strip()

            # Bilgileri | işaretinden ayırdık.
            parts = line.split("|")

            try:

                # Her satırda 5 bilgi olması gerektiğini kontrol ettik.
                if len(parts) != 5:
                    raise ValueError

                code, name, category, price, stock = parts

                # Ürün kodlarını büyük harfe çevirdik.
                code = code.upper()

                # Kategorinin geçerli olup olmadığını kontrol ettik.
                if category not in CATEGORIES:
                    raise ValueError

                # Fiyatı float, stok miktarını integer yaptık.
                price = float(price)
                stock = int(stock)

                # Her ürün için MenuItem nesnesi oluşturduk.
                item = MenuItem(code, name, category, price, stock)

                # Oluşturduğumuz ürünü dictionary içine ekledik.
                menu[code] = item

            except ValueError:

                # Hatalı satır varsa programın kapanmasını engelledik.
                print(f"Skipped line {number}: {line}")

    return menu


# Güncellenen stokları dosyaya kaydetmek için bu fonksiyonu yazdık.
def save_menu(menu):

    # Eski stokları güncellemek için w modunu kullandık.
    with open(DATA / "menu.txt", "w", encoding="utf-8") as file:

        for item in menu.values():
            file.write(item.to_line() + "\n")


# Yeni siparişi dosyaya eklemek için bu fonksiyonu yazdık.
def append_order(order):

    # Eski siparişlerin silinmemesi için a modunu kullandık.
    with open(DATA / "orders.txt", "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


# Önceden verilen siparişleri okumak için bu fonksiyonu oluşturduk.
def load_orders():

    # Siparişleri saklamak için boş bir liste oluşturduk.
    orders = []

    path = DATA / "orders.txt"

    # Dosya henüz oluşmadıysa boş liste döndürdük.
    if not path.exists():
        return orders

    with open(path, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            # Boş satırları okumamak için kontrol ettik.
            if not line:
                continue

            order_id, customer, item_text, total = line.split("|")

            # Ürün kodlarını ve miktarlarını tutmak için dictionary kullandık.
            items = {}

            for item in item_text.split(","):

                code, quantity = item.split(":")

                items[code] = int(quantity)

            # Sipariş bilgilerini tuple olarak listeye ekledik.
            orders.append(
                (int(order_id), customer, items, float(total))
            )

    return orders


# Satış raporunu dosyaya kaydetmek için bu fonksiyonu yazdık.
def write_report(lines):

    with open(DATA / "report.txt", "w", encoding="utf-8") as file:

        for line in lines:
            file.write(line + "\n")
