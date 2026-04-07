# Datos
salario_diario = 500
dias_trabajados = 22

# Cálculo del salario bruto
salario_bruto = salario_diario * dias_trabajados

# Descuentos
descuento_seguro = salario_bruto * 0.10
descuento_ahorro = salario_bruto * 0.05

# Salario neto
salario_neto = salario_bruto - (descuento_seguro + descuento_ahorro)

# Mostrar resultados
print("Salario bruto: Q", salario_bruto)
print("Descuento por seguro: Q", descuento_seguro)
print("Descuento por ahorro: Q", descuento_ahorro)
print("Salario neto: Q", salario_neto)