class Vehicle:

    def __init__(self,max,mile):
        self.max_speed = max
        self.mileage = mile

modelX = Vehicle(240,18)

modelY = Vehicle(280,22)

print("modelX Max Speed:",modelX.max_speed)
print("modelX Mileage",modelX.mileage)

print("modelY Max Speed:",modelY.max_speed)
print("modelY Mileage",modelY.mileage)