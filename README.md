# Semana-8: Sistema de Gestión de Restaurante - Versión Avanzada (SOLID & Herencia)

Mi nombre es Tayana Maldonado y en este apartado indico los cambios que tiene este programa trabajado semana con semana.
Este repositorio contiene una versión mejorada y modular del sistema `restaurante_app` desarrollado en Python empleando **Programación Orientada a Objetos** y aplicando de forma práctica los principios metodológicos **SOLID**.

## Descripción del Proyecto
El programa implementa un menú interactivo por terminal dinámica que permite la administración en memoria de menús gastronómicos y clientes del establecimiento. Resuelve de forma nativa la coexistencia y manipulación homogénea de productos alimentarios generales y líquidos específicos mediante relaciones de abstracción.

### Principios SOLID Implementados:
* **S — Responsabilidad Única (SRP):** Cada archivo tiene un único propósito claro. Los modelos representan únicamente la estructura de datos, el archivo `restaurante.py` procesa y valida la lógica del negocio de las listas, y `main.py` actúa estrictamente como la capa de visualización e interacción de consola.
* **O — Abierto/Cerrado (OCP):** La incorporación de la entidad `Bebida` extiende las capacidades del sistema sin modificar ni comprometer la infraestructura interna de la clase base `Producto` ni las colecciones de almacenamiento del servicio operativo.
* **L — Sustitución de Liskov (LSP):** Un objeto de tipo `Bebida` reemplaza sin conflictos e interrupciones sintácticas a un objeto de tipo `Producto` dentro de la colección global, garantizando que el método polimórfico responda óptimamente bajo un comportamiento uniforme.

## Estructura Estricta del Proyecto
```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
