from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


# Crear restaurante
mi_restaurante = Restaurante()

# Crear platillos
platillo1 = Platillo("Hamburguesa", 8.50, True, 650)
platillo2 = Platillo("Pizza", 10.00, True, 850)

# Crear bebidas
bebida1 = Bebida("Jugo de Naranja", 2.50, True, 350)
bebida2 = Bebida("Gaseosa", 1.75, False, 500)

# Agregar productos
mi_restaurante.agregar_producto(platillo1)
mi_restaurante.agregar_producto(platillo2)
mi_restaurante.agregar_producto(bebida1)
mi_restaurante.agregar_producto(bebida2)

# Mostrar productos
mi_restaurante.mostrar_productos()

# Cambiar precio utilizando encapsulación
platillo1.cambiar_precio(9.00)

print("\nDespués de actualizar el precio:\n")

platillo1.mostrar_informacion()
