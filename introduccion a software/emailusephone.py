#ejemplo Carlos Andre castanon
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


