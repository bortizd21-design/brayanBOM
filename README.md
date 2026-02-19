[repartidor.py](https://github.com/user-attachments/files/25422764/repartidor.py)

ZONAS = {
    "Marbella": {"km": 10, "tarifa": 10000},
    "Torices":  {"km": 15, "tarifa": 25000},
    "Boston": {"km": 30, "tarifa": 70000},
}

REPARTIDORES = {
    "Luis":     ["Centro"],
    "Roly":     ["Torices", "Marbella"],
    "Dionisio": ["Boston"],
    "Blerida":  ["Torices"],
}

pedidos = []


def registrar_pedido(nombre, direccion, telefono, zona):
    pedido = {
        "id": len(pedidos) + 1,
        "nombre": nombre,
        "direccion": direccion,
        "telefono": telefono,
        "zona": zona,
        "repartidor": None,
        "tarifa": None,
    }
    pedidos.append(pedido)
    print("Pedido registrado para", nombre)
    return pedido

def obtener_ruta(zona):
    if zona not in ZONAS:
        print("Zona no encontrada")
        return
    info = ZONAS[zona]
    print("Zona:", zona, "| Km:", info["km"], "| Tarifa:", info["tarifa"])

def asignar_repartidor(pedido):
    zona = pedido["zona"]
    for rep in REPARTIDORES:
        if zona in REPARTIDORES[rep]:
            pedido["repartidor"] = rep
            print("Repartidor:", rep)
            return
    print("No hay repartidor para esa zona")

def calcular_tarifa(pedido):
    zona = pedido["zona"]
    if zona in ZONAS:
        pedido["tarifa"] = ZONAS[zona]["tarifa"]
        print("Tarifa:", pedido["tarifa"])

def procesar_pedido(nombre, direccion, telefono, zona):
    print("\n" + "="*40)
    p = registrar_pedido(nombre, direccion, telefono, zona)
    obtener_ruta(zona)
    asignar_repartidor(p)
    calcular_tarifa(p)
    print("="*40)


procesar_pedido("Carlos", "Cra 5 #10-20", "3001234567", "Torices")
procesar_pedido("Ana",    "Cl 30 #8-15",  "3119876543", "Marbella")
procesar_pedido("Blerida",    "Cl 30 #8-15",  "3119876543", "Marbella")
