# Datos de entrada
transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

# Diccionario para almacenar los balances
balances = {}

# Procesar cada transacción usando unpacking completo
for fecha, cliente, tipo, monto, moneda in transacciones:
    # Inicializar balance del cliente si no existe
    if cliente not in balances:
        balances[cliente] = 0
    
    # Actualizar balance según el tipo de transacción
    if tipo == "deposito":
        balances[cliente] += monto
    elif tipo == "retiro":
        balances[cliente] -= monto

# Mostrar balances por cliente
print("Balances finales por cliente:")
print("-" * 35)
for cliente, balance in balances.items():
    print(f"{cliente}: ${balance:,.2f} MXN")

# Determinar cliente con mayor balance usando unpacking
print("\n" + "=" * 45)

# Opción 1: Usando max() con unpacking en items()
cliente_top, balance_top = max(balances.items(), key=lambda x: x[1])
print(f"🏆 Cliente con mayor balance:")
print(f"   {cliente_top} con ${balance_top:,.2f} MXN")

# Opción 2: Usando unpacking extendido con *
print("\n" + "=" * 45)
print("Demostración adicional de unpacking extendido:")

# Crear listas separadas usando unpacking extendido
clientes = []
montos = []

# Otra forma de procesar usando unpacking selectivo
for *datos, monto, moneda in transacciones:
    # *datos contiene [fecha, cliente, tipo]
    fecha, cliente, tipo = datos
    print(f"Transacción procesada: {cliente} - {tipo} - ${monto} {moneda}")

# Ejemplo de unpacking de diccionarios con **
print("\n" + "=" * 45)
print("Formato de reporte usando **kwargs:")

def generar_reporte_cliente(**kwargs):
    """Función que recibe datos de cliente usando **kwargs"""
    reporte = f"Cliente: {kwargs.get('nombre', 'N/A')}\n"
    reporte += f"Balance: ${kwargs.get('balance', 0):,.2f} MXN\n"
    reporte += f"Transacciones: {kwargs.get('num_transacciones', 0)}"
    return reporte

# Demostrar ** con el cliente con mayor balance
reporte_top = generar_reporte_cliente(
    nombre=cliente_top,
    balance=balance_top,
    num_transacciones=sum(1 for t in transacciones if t[1] == cliente_top)
)

print(reporte_top)