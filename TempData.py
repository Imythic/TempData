print("Welcome to Temperature Data Calc.")

def calculate_average(num, val):
  average = (num + val) / 2
  return average   # ✅ return the value, not the function itself

# ✅ function calls must be OUTSIDE the function
print(calculate_average(10, 6))     # 8.0
print(calculate_average(3, 7))      # 5.0
print(calculate_average(100, 200))  # 150.0

print()

# Made a class for temperature data
class TemperatureData:
    def __init__(self, name, readings):
        self.name = name
        self.readings = readings

    def calculateAvgTemperatureF(self):
        return sum(self.readings) / len(self.readings)

    def findHighestTemperatureF(self):
        return max(self.readings)

    def findLowestTemperatureF(self):
        return min(self.readings)

    def calculate_range(self):
        return max(self.readings) - min(self.readings)
        
    def to_celsius(self, f):
        return (f - 32) * 5/9

    def convert_readings_to_celsius(self):
        return [self.to_celsius(f) for f in self.readings]

    def calculateAvgTemperatureC(self):
        return self.to_celsius(self.calculateAvgTemperatureF())

    def findHighestTemperatureC(self):
        return self.to_celsius(self.findHighestTemperatureF())

    def findLowestTemperatureC(self):
        return self.to_celsius(self.findLowestTemperatureF())

# Listing all the reading into the list 
sensor_readings = [54, 44, 47, 46, 32, 45, 23, 64]

# Creating a sensor object
sensor = TemperatureData("West sensor ", sensor_readings)

print("Sensor is:", sensor.name)
print()
print("Average temperature in (F) is:", sensor.calculateAvgTemperatureF())
print("Highest temperature in (F) is:", sensor.findHighestTemperatureF())
print("Lowest temperature in (F) is:", sensor.findLowestTemperatureF())
print("Calculated Range is:", sensor.calculate_range())
print()
print("Readings in Celsius:", sensor.convert_readings_to_celsius())
print("Average Temp in (C) is:", sensor.calculateAvgTemperatureC())
print("Highest Temp in (C) is:", sensor.findHighestTemperatureC())
print("Lowest Temp in (C) is:", sensor.findLowestTemperatureC())
  