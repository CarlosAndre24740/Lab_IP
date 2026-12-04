# =========================================================
# CLASES
# =========================================================

class Patron:
    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def get_email(self):
        return self.email

    def set_email(self, email):
        self.email = email

    def get_phone(self):
        return self.phone

    def set_phone(self, phone):
        self.phone = phone


class FoodItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def get_price(self):
        return self.price

    def set_price(self, price):
        self.price = price


class MealOrder:
    def __init__(self, patron, first_item, date, status,
                 payment_method, delivery_location, delivery_time):
        self.patron = patron
        self.items = [first_item]
        self.date = date
        self.status = status
        self.payment_method = payment_method
        self.delivery_location = delivery_location
        self.delivery_time = delivery_time

    def get_patron(self):
        return self.patron

    def get_items(self):
        return self.items

    def get_date(self):
        return self.date

    def set_date(self, date):
        self.date = date

    def get_status(self):
        return self.status

    def set_status(self, status):
        self.status = status

    def get_payment_method(self):
        return self.payment_method

    def set_payment_method(self, payment_method):
        self.payment_method = payment_method

    def get_delivery_location(self):
        return self.delivery_location

    def set_delivery_location(self, delivery_location):
        self.delivery_location = delivery_location

    def get_delivery_time(self):
        return self.delivery_time

    def set_delivery_time(self, delivery_time):
        self.delivery_time = delivery_time


# =========================================================
# PRUEBAS
# =========================================================

def print_order(order):
    print("Patron: " + order.get_patron().get_name())
    print("Items:")
    for item in order.get_items():
        print(item.get_name() + " - " + str(item.get_price()))
    print("Fecha: " + order.get_date())
    print("Estado: " + order.get_status())
    print("Método de pago: " + order.get_payment_method())
    print("Lugar de entrega: " + order.get_delivery_location())
    print("Hora de entrega: " + order.get_delivery_time())


# ---------- Pruebas de Patron ----------
print("=== Pruebas de Patron ===")
patron1 = Patron(name="Andre13", email="andre13@example.com", phone="494-106-3645")
patron2 = Patron(name="Pepito12", email="pepito12@example.com", phone="494-103-3007")

print("Objeto Patron 1")
print("Nombre: " + patron1.get_name())
print("Correo electrónico: " + patron1.get_email())
print("Teléfono: " + patron1.get_phone())

patron1.set_name("Carlos")
print("Nombre actualizado: " + patron1.get_name())
patron1.set_email("carlos@example.com")
print("Correo electrónico actualizado: " + patron1.get_email())
patron1.set_phone("494-100-0999")
print("Teléfono actualizado: " + patron1.get_phone())

print("Objeto Patron 2")
print("Nombre: " + patron2.get_name())
print("Correo electrónico: " + patron2.get_email())
print("Teléfono: " + patron2.get_phone())

patron2.set_name("Fabiola")
print("Nombre actualizado: " + patron2.get_name())
patron2.set_email("fabiola@example.com")
print("Correo electrónico actualizado: " + patron2.get_email())
patron2.set_phone("494-942-7800")
print("Teléfono actualizado: " + patron2.get_phone())
print()


# ---------- Pruebas de FoodItem ----------
print("=== Pruebas de FoodItem ===")
food_item1 = FoodItem(name="sandwich de pollo", price=25.0)
food_item2 = FoodItem(name="sopa de vegetales", price=30.0)

print("Objeto food_item1")
print("Nombre: " + food_item1.get_name())
print("Precio: " + str(food_item1.get_price()))

print("Objeto food_item2")
print("Nombre: " + food_item2.get_name())
print("Precio: " + str(food_item2.get_price()))
print()


# ---------- Pruebas de MealOrder ----------
print("=== Pruebas de MealOrder ===")
order1 = MealOrder(
    patron=patron1,
    first_item=food_item1,
    date="2026-10-12",
    status="Pending",
    payment_method="Card",
    delivery_location="Building A",
    delivery_time="13:00"
)
print("Objeto MealOrder 1")
print_order(order1)

order1.set_status("Delivered")
print("Estado actualizado: " + order1.get_status())
print()

order2 = MealOrder(
    patron=patron2,
    first_item=food_item2,
    date="2026-10-12",
    status="Pending",
    payment_method="Cash",
    delivery_location="Building B",
    delivery_time="14:30"
)
print("Objeto MealOrder 2")
print_order(order2)
