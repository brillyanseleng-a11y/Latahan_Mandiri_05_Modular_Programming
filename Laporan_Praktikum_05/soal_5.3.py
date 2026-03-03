celcius_ke_fahrenheit = lambda C: (9/5) * C + 32
celcius_ke_reamur = lambda C: 0.8 * C

C = float(input("Input C = "))
print("Output F =", celcius_ke_fahrenheit(C))

C = float(input("Input C = "))
print("Output R =", celcius_ke_reamur(C))

C = float(input("Input = "))
print("Output F =", celcius_ke_fahrenheit(C))