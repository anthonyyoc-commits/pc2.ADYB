
# Monto total
herencia = 10000
nombre_banco = "Banco Industrial"

# Cálculos
inversion = herencia * 0.40
ahorro = herencia * 0.25
gastos = herencia - (inversion + ahorro)

# Resultados
print("Distribución de la herencia:")
print("----------------------------")
print("Inversión en negocio (40%): Q", inversion)
print(f"Ahorro en {nombre_banco} (25%): Q", ahorro)
print("Gastos personales (resto): Q", gastos)