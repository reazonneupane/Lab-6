class Person2:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Address:
    def __init__(self, street, city, zipcode):
        self.street = street
        self.city = city
        self.zipcode = zipcode

class Contact:
    def __init__(self, person, address):
        self.person = person
        self.address = address

    def display_contact(self):
        print(f"Name: {self.person.name}, Age: {self.person.age}")
        print(f"Address: {self.address.street}, {self.address.city}, {self.address.zipcode}")


p = Person2("Reazon", 25)
a = Address("123 XYZ street", "Kathmandu", "44600")
c = Contact(p, a)
c.display_contact()