# ACTIVITY 1
class phone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery  
        self.is_on = False
    
    # turn on phone
    def power_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON 🔋")
        else:
            print(f"{self.brand} {self.model} is already ON")
    
    # check storage
    def check_storage(self):
        print(f"{self.model} has {self.storage}GB of storage.")

    # turn off phone
    def power_off(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.brand} {self.model} is shutting down... ")
        else:
            print(f"{self.brand} {self.model} is OFF")

# Inheritance 
class proModel(phone):
    def __init__(self, brand, model, storage, battery, camera):
        super().__init__(brand, model, storage, battery)
        self.camera = camera 
    
    def take_photo(self):
        if self.is_on:
            print(f"{self.brand} {self.model} took a photo with {self.camera}MP camera 📸")
        else:
            print("Turn on the phone first before taking a photo!")

phone1 = phone("Vivo", "v30-lite", 256, 5000)
phone1.power_on()
phone1.check_storage()
phone1.power_off()

pro_phone = proModel("Vivo", "X200 Pro", 512, 6000,  200)
pro_phone.power_on()
pro_phone.take_photo()
pro_phone.power_off()

# ACTIVITY 2

class Vehicle:
    def move(self):
        pass 

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()