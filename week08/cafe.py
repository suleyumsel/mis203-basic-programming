
# Kategoriler sabit olduğu için tuple kullandık.
CATEGORIES = ("coffee", "tea", "food")


# Kafedeki ürünleri temsil etmek için bu sınıfı oluşturduk.
class MenuItem:

    # Her ürünün sahip olacağı özellikleri tanımladık.
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    # İstenen miktarın stokta olup olmadığını kontrol ettik.
    def can_sell(self, quantity):
        return 1 <= quantity <= self.stock

    # Stok yeterliyse satılan miktarı stoktan çıkardık.
    def sell(self, quantity):
        if self.can_sell(quantity):
            self.stock -= quantity
            return True

        return False

    # Ürün bilgilerini txt dosyasına yazabilmek için
    # aralarına | işareti koyduk.
    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    # Ürünlerin ekranda düzenli görünmesi için bu metodu kullandık.
    def __str__(self):
        return f"{self.code:<5}{self.name:<15}{self.category:<9}{self.price:>6.2f} TRY   stock: {self.stock}"


# Müşterilerin siparişlerini tutmak için bu sınıfı oluşturduk.
class Order:

    # Her siparişin numarasını, müşterisini ve ürünlerini tanımladık.
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []

    # Siparişe ürün eklemek için bu metodu oluşturduk.
    def add(self, item, quantity):

        # Önce ürünün satılıp satılamadığını kontrol ettik.
        if item.sell(quantity):

            # Ürünün fiyatıyla miktarını çarparak toplamı bulduk.
            line_total = item.price * quantity

            # Ürün bilgilerini tuple olarak listeye ekledik.
            self.lines.append(
                (item.code, item.name, quantity, line_total)
            )

            return True

        return False

    # Siparişteki bütün ürünlerin toplam fiyatını hesapladık.
    def subtotal(self):
        total = 0

        for line in self.lines:
            total += line[3]

        return total

    # Sipariş 300 TL veya üzerindeyse yüzde 10 indirim yaptık.
    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10

        return 0

    # Ara toplamdan indirimi çıkararak ödenecek tutarı bulduk.
    def total(self):
        return self.subtotal() - self.discount()

    # Siparişi txt dosyasına kaydedilecek şekle getirdik.
    def to_line(self):

        # Aynı ürün birden fazla eklenirse miktarlarını topladık.
        items = {}

        for code, name, quantity, line_total in self.lines:
            if code in items:
                items[code] += quantity
            else:
                items[code] = quantity

        # Ürün kodlarını ve miktarlarını bir listeye ekledik.
        item_list = []

        for code, quantity in items.items():
            item_list.append(f"{code}:{quantity}")

        # Ürünleri virgülle birbirinden ayırdık.
        item_text = ",".join(item_list)

        return f"{self.order_id}|{self.customer}|{item_text}|{self.total():.2f}"

    # Müşteriye sipariş fişini göstermek için bu metodu yazdık.
    def receipt(self):
        receipt_lines = []

        receipt_lines.append(
            f"--- Order {self.order_id}: {self.customer} ---"
        )

        # Siparişteki her ürünü fişe ekledik.
        for code, name, quantity, line_total in self.lines:
            receipt_lines.append(
                f"{quantity} x {name:<18}{line_total:>7.2f} TRY"
            )

        # Ara toplamı, indirimi ve son fiyatı fişe ekledik.
        receipt_lines.append(f"Subtotal: {self.subtotal():.2f} TRY")
        receipt_lines.append(f"Discount: {self.discount():.2f} TRY")
        receipt_lines.append(f"Total: {self.total():.2f} TRY")

        # Her bilginin ayrı satırda görünmesini sağladık.
        return "\n".join(receipt_lines)
