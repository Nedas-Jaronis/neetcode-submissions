class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.big = big
        self.small = small
        self.medium = medium

    def addCar(self, carType: int) -> bool:
        if carType == 1:
            if self.big < 1:
                return False
            self.big -= 1
            return True
        elif carType == 2:
            if self.medium < 1:
                return False
            self.medium -= 1
            return True
        elif carType == 3:
            if self.small < 1:
                return False
            self.small -= 1
            return True
        else:
            return False
