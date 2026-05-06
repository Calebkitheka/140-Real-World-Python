# program that converts a temperature reading from a sensor in Celsius to Fahrenheit for an HVAC system
celsius = float(input("Enter sensor temperature in °C: "))
fahrenheit = (celsius * 9/5) + 32
print(f"HVAC System Input: {fahrenheit:.1f}°F")