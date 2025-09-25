import tkinter as tk


cliente = {

    "nombre(s)": "Mitzy Guadalupe",
    "apellido_p": "Monjaraz",
    "apellido_m": "Bárcenas",
    "fecha_nac": "03/05/2009",
    "domicilio": "AV. Dolores"
}

numero_cuenta = "123456789"
saldo = 5000  

movimientos = []

def agregar_movimiento(fecha, descripcion, cargo=0, abono=0):
    global saldo
    if cargo > 0:
        if saldo - cargo >= 0: 
            saldo -= cargo
        else:
            return  
    elif abono > 0:
        saldo += abono

    mov = {
        "fecha": fecha,
        "descripcion": descripcion,
        "cargo": cargo,
        "abono": abono,
        "saldo": saldo
    }
    movimientos.append(mov)

agregar_movimiento("01/09/2025", "Depósito inicial", abono=500)
agregar_movimiento("02/09/2025", "Supermercado", cargo=300)
agregar_movimiento("03/09/2025", "Netflix", cargo=150)
agregar_movimiento("04/09/2025", "Nómina", abono=1000)
agregar_movimiento("05/09/2025", "Gasolina", cargo=400)
agregar_movimiento("06/09/2025", "Comida rápida", cargo=200)
agregar_movimiento("07/09/2025", "Depósito extra", abono=800)
agregar_movimiento("08/09/2025", "Ropa", cargo=600)
agregar_movimiento("09/09/2025", "Farmacia", cargo=250)
agregar_movimiento("10/09/2025", "Ahorro", abono=700)


print("=== ESTADO DE CUENTA ===\n")
print("Cliente:", cliente["nombre(s)"], cliente["apellido_p"], cliente["apellido_m"])
print("Fecha de nacimiento:", cliente["fecha_nac"])
print("Domicilio:", cliente["domicilio"])
print("Número de cuenta:", numero_cuenta)
print("Saldo final:", saldo, "\n")

print("Movimientos:")
print("{:<12} {:<20} {:<10} {:<10} {:<10}".format("Fecha", "Descripción", "Cargo", "Abono", "Saldo"))

total_cargos = 0
total_abonos = 0

for mov in movimientos:
    print("{:<12} {:<20} {:<10} {:<10} {:<10}".format(
        mov["fecha"], mov["descripcion"], mov["cargo"], mov["abono"], mov["saldo"]
    ))
    total_cargos += mov["cargo"]
    total_abonos += mov["abono"]

print("\nTotales -> Cargos:", total_cargos, "| Abonos:", total_abonos, "| Saldo final:", saldo)

