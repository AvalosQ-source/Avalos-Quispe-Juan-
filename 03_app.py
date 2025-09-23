#variables
#Las variables son palabras especificas que utilizamos para almacenar y asignar valores especificos que podemos recuperar en cualquier momento

#Variable nombre
Nombre="Juan"
telefono=903028909
Name="Jose"
#Visualizando el contenido de las variables
print(nombre)
print(telefono)
print(name)

#jugando con variables
age=30
print(age)
print(f"Edad: {age}")

district = "San Luis"
print(district)
print(f"Nombre de Distrito: {district}")

# Precio de un producto
price = 45.99
print(price)
print(f"El precio es: {price}")

# Es un cliente activo
is_active_client = True
print(is_active_client)
print(f"¿Está activo? {is_active_client}")

# Trabajando con fechas
from datetime import date
fecha_clase = date(2025, 9, 22) # (yyyy, mm, dd)
print(fecha_clase)
print(f"La fecha de hoy es: {fecha_clase}")
fecha_formateada = fecha_clase.strftime("%d/%m/%Y")
print(f"La fecha con formato es: {fecha_formateada}")