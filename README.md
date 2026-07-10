# Sistema de Gestión de Restaurante

Aplicación de consola desarrollada en Python para la gestión de productos y clientes de un restaurante, aplicando principios avanzados de Programación Orientada a Objetos (POO), encapsulamiento y arquitectura modular.

## Estructura del Proyecto

El repositorio sigue estrictamente la arquitectura modular requerida:

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py      # Clase con encapsulamiento y validación (@property y @setter)
│   └── cliente.py       # Clase optimizada mediante el uso de @dataclass
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   # Lógica de negocio y persistencia temporal en memoria RAM
│
├── main.py              # Interfaz de usuario por consola con control de excepciones
└── README.md            # Documentación del proyecto
```

## Características Técnicas Implementadas

* **Encapsulamiento Robusto**: Atributos privados controlados en la clase `Producto` que impiden el registro de precios negativos o campos vacíos.
* **Manejo de Excepciones**: Bloques `try/except` en la interfaz para capturar errores de usuario (`ValueError`) sin interrumpir la ejecución del programa.
* **Búsquedas Avanzadas**: Filtros de coincidencia parcial ignorando mayúsculas y minúsculas (`.lower()`).
* **Dataclasses**: Implementación moderna y limpia de estructuras de datos para entidades simples (`Cliente`).

## Cómo ejecutar el proyecto

1. Abre tu terminal en la raíz del proyecto.
2. Ejecuta el archivo principal:
   ```bash
   python main.py
   ```

## 👤 Autor y Detalles del Curso
* **Estudiante**: Mabela del Cisne Salazar Ren
* **Profesor**: Kevin Bolivar Lascano Sanchez
* **Asignatura**: Programación Orientada a Objetos (POO)
