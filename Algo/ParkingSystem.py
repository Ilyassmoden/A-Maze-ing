class ParkingSystem:

    def __init__(self, big: int, medium: int, small: int):
        self.big = big
        self.medium =  medium
        self.small = small

    def addCar(self, carType: int) -> bool:
        if(carType == 1 and self.big > 0):
            self.big -= 1
        elif(carType == 2 and self.medium > 0):
            self.medium -= 1
        elif(carType == 3 and self.small > 0):
            self.small -= 1
        else:
            return False
        return True
    @staticmethod
    def is_valid_type(carType: int) -> bool:
        if(carType > 0 and carType <= 3):
            return True
        return False
    @classmethod
    def create_default(cls):
        return cls(2, 3, 5)

class ElectricParkingSystem(ParkingSystem):
        def __init__(self, big, medium, small, charging_slots):
            super().__init__(big, medium, small)
            self.charging_slots = charging_slots
        def addCar(self,carType: int) -> bool:
                if(super().addCar(carType) == True):
                    if(self.charging_slots > 0):
                        self.charging_slots -= 1
                        return True
                return False 
            
parking = ParkingSystem.create_default()

print(ParkingSystem.is_valid_type(5))
print(parking.addCar(1))
print(parking.addCar(2))

electric = ElectricParkingSystem(1, 1, 1, 2)

print(electric.addCar(1))
print(electric.addCar(2))
print(electric.addCar(3))