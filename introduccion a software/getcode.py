#ejemplo clase
class patron:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
    def get_name(self):
        return self.name
    def set_name(self, name):
        self.name = name 

patron2 = patron ("Luis", "luis@example.com")
patron1 = patron ("Ana", "ana_phone: 494676767")
patron2 = patron ("Luis", "luis_phone: 494676767")

print("nObjeto patron 1")
print("nombre:" + patron1.name)
print("phone:" + patron1.phone)


print("nObjeto patron 2")
print("name:" + patron2.name)
print("phone:" + patron2.phone)

print("\nobjeto patron 1")
print("nombre: " + patron.get_name())
patron1.set_name("Ana Maria")
print("nombre : " + patron1.get_name())


print("\nobjeto Ptron 2")
print("nombre : " + patron2.get_name())