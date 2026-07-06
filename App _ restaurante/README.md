# Sistema de Restaurante - Programación Orientada a Objetos

## Estudiante

Adriana Marcela Portilla Guaman

## Descripción

Este proyecto representa un sistema básico de restaurante desarrollado en Python aplicando los principios de la Programación Orientada a Objetos. Permite registrar productos del restaurante mediante una estructura basada en herencia.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
├── servicios/
│   └── restaurante.py
└── main.py
```

## Herencia

La clase `Producto` es la clase padre, mientras que `Platillo` y `Bebida` heredan sus atributos y métodos utilizando `super()`.

## Encapsulación

El atributo `__precio` fue encapsulado para proteger su acceso. Se utilizan los métodos `obtener_precio()` y `cambiar_precio()` para consultarlo y modificarlo, validando que el precio sea mayor que cero.

## Polimorfismo

El método `mostrar_informacion()` fue sobrescrito en las clases `Platillo` y `Bebida`. Al recorrer la lista de productos desde la clase `Restaurante`, cada objeto muestra su información de acuerdo con su tipo.

## Reflexión

La Programación Orientada a Objetos permite organizar mejor el código, reutilizar funcionalidades mediante la herencia, proteger la información con encapsulación y hacer que los programas sean más fáciles de mantener y ampliar.