class Patron:
    def __init__(self, phone, email, name):
        self.email = email
        self.phone = phone
        self.name = name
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

first_item = FoodItem("sandwich de pollo", 25.0)
food_item2 = FoodItem("sopa de vegetales", 30.0)

print("Objeto first_item" )
print("Precio: " + str(first_item.get_price()))
print("price: " + str(first_item.get_price()))

print("Objeto food_item2" )
print("Nombre: " + str(food_item2.get_name()))
print("price: " + str(food_item2.get_price()))



patron1 = Patron("andre13", "andre13@example.com", "494-106-3645")
patron2 = Patron("pepito12", "pepito12@example.com", "494-103-3007")

print("Objeto Patron 1" )
print("Nombre: " + patron1.get_name())
print("Correo electrónico: " + patron1.get_email())
print("Teléfono: " + patron1.get_phone())

patron1.set_name ("carlos")  
print("Nombre actualizado: " + patron1.get_name())
patron1.set_email("carlos@example.com")
print("Correo electrónico actualizado: " + patron1.get_email())
patron1.set_phone("494-100-0999")
print("Teléfono actualizado: " + patron1.get_phone())

print("Objeto Patron 2")
print("Nombre: " + patron2.get_name())
print("Correo electrónico: " + patron2.get_email())
print("Teléfono: " + patron2.get_phone())

patron2.set_name("fabiola")
print("Nombre actualizado: " + patron2.get_name())
patron2.set_email("fabiola@example.com")
print("Correo electrónico actualizado: " + patron2.get_email())
patron2.set_phone("494-942-7800")
print("Teléfono actualizado: " + patron2.get_phone())

class MealOrder:
    def __init__(self, patron, first_item):
        self.patron = patron
        self.items = [first_item]
    def get_patron(self):
        return self.patron
    def get_items(self):
        return self.items

meal_order1 = MealOrder(patron1, first_item)
print("Objeto MealOrder 1")
print("Patron: " + meal_order1.get_patron().get_name())
print("Items:")
