def analizar_ventas(ventas):
   
    venta_mayor = max(ventas)
    venta_menor = min(ventas)
    promedio = sum(ventas) / len(ventas)
    
    return venta_mayor, venta_menor, promedio


# Pruebas
ventas = [1200, 850, 1020, 2100, 1750, 980]

mayor, menor, promedio = analizar_ventas(ventas)

print("\nAnálisis de ventas:")
print("Venta mayor:", mayor)
print("Venta menor:", menor)
print("Promedio de ventas:", promedio)
