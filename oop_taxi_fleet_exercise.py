class Vehicle:
    def __init__(self, driver_name, plate_number):
        self.driver_name = driver_name
        self.plate_number = plate_number
        self._is_active = True
        self.__base_price = 20000
        self.trip_count = 0
    
    def start_service(self):
        self._is_active = True

    def stop_service(self):
        self._is_active = False
    
    def calculate_fare(self, distance, is_peak_hour=False):
        total = self.__base_price * distance

        if is_peak_hour == True:
            total *= 1.3

        return total
    
    def register_trip(self, distance, is_peak_hour=False):
        if self._is_active == True:
            total = self.calculate_fare(distance, is_peak_hour)
            self.trip_count += 1
            print("Trip registered successfully.")
            return total
        else:
            print("Taxi is not active")

    def show_trip_count(self):
        print("Trip Count:", self.trip_count)
    
    def show_info(self):
        print("Driver Name:", self.driver_name)
        print("Plate Number:", self.plate_number)

class RegularTaxi(Vehicle):
    def __init__(self, driver_name, plate_number):
        super().__init__(driver_name, plate_number)


class VIPTaxi(Vehicle):
    def __init__(self, driver_name, plate_number):
        super().__init__(driver_name, plate_number)
        self._luxury_fee = 15000

    def calculate_fare(self,distance, is_peak_hour=False):
        total = super().calculate_fare(distance) + self._luxury_fee

        if is_peak_hour == True:
            total *= 1.3

        return total

class DeliveryMotorcycle(Vehicle):
    def __init__(self, driver_name, plate_number):
        super().__init__(driver_name, plate_number)
        self.delivery_count = 0
    
    def calculate_fare(self, distance, is_peak_hour=False):
        total = distance * 10000

        if is_peak_hour == True:
            total *= 1.3

        return total

    def deliver_order(self):
        self.delivery_count += 1


regular = RegularTaxi("Gholam", 1232)
vip = VIPTaxi("Shantiya", 8694)
motorcycle = DeliveryMotorcycle("Mmd", 2564)

print("----- Regular Taxi -----")
regular.show_info()

print("----- VIP Taxi -----")
vip.show_info()

print("----- Delivery Motorcycle -----")
motorcycle.show_info()

regular.start_service()
print("Regular Status:", regular._is_active)

vip.start_service()
print("VIP Status:", vip._is_active)

motorcycle.start_service()
print("Motorcycle Status:", motorcycle._is_active)

print("----------")
print("regular total:", regular.calculate_fare(5))
print("regular total at peak hour:", regular.calculate_fare(5, True))


print("----------")
print("vip total:", vip.calculate_fare(5))
print("vip total at peak hour:", vip.calculate_fare(5, True))


print("----------")
print("motorcycle total:", motorcycle.calculate_fare(5))
print("motorcycle total at peak hour:", motorcycle.calculate_fare(5, True))


motorcycle.deliver_order()
motorcycle.deliver_order()
print("----------")
print("Delivery Orders:", motorcycle.delivery_count)

print("----------")
vip.stop_service()
print("VIP Status:", vip._is_active)
print("VIP Trip", vip.register_trip(5))

print("----------")
vip.start_service()
print("VIP Status:", vip._is_active)
print("VIP Trip", vip.register_trip(5))

regular.register_trip(5)
regular.register_trip(10)

vip.register_trip(5)

vip.stop_service()
vip.register_trip(3)

motorcycle.register_trip(2)
motorcycle.register_trip(4)
motorcycle.register_trip(6)

print("----------")
regular.show_trip_count()
vip.show_trip_count()
motorcycle.show_trip_count()

vehicles = [regular, vip, motorcycle]

for vehicle in vehicles:
    print("----------")
    vehicle.show_info()
    print("Fare:", vehicle.calculate_fare(5))
    vehicle.show_trip_count()

