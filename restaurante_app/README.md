# Proyecto restaurante_app - Semana 9

**Estudiante:** Samuel Bonilla  
**Asignatura:** Programación Orientada a Objetos  
**Semana:** 9  
**Fecha:** 16 de Agosto del 2026

---

## Descripción del Sistema

**restaurante_app** es un sistema de gestión de restaurante desarrollado en Python que implementa estructuras de datos fundamentales (listas, tuplas, diccionarios y conjuntos) para administrar productos y usuarios de forma eficiente. El sistema permite registrar, buscar, actualizar, eliminar y listar productos, así como gestionar usuarios del sistema. Además, incluye capacidad de persistencia de datos en archivos JSON.

El proyecto mantiene una arquitectura modular clara, separando las responsabilidades entre modelos, servicios e interfaz de usuario por consola.

---

## Estructura del Proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py          # Clase Producto
│   └── usuario.py           # Clase Usuario
├── servicios/
│   ├── __init__.py
│   └── restaurante.py       # Servicio Restaurante
├── main.py                  # Interfaz de usuario por consola
├── persistencia_json.py     # Utilidad para guardar/cargar datos en JSON
├── datos/                   # Carpeta de datos (generada al usar opción guardar)
│   ├── productos.json       # Archivo de productos persistido
│   └── usuarios.json        # Archivo de usuarios persistido
└── README.md                # Este archivo
```

---

## Responsabilidades de Componentes

### `modelos/producto.py`
- **Clase Producto:** Representa un producto disponible en el restaurante
- **Atributos principales:**
  - `codigo`: Identificador único del producto (no puede duplicarse)
  - `nombre`: Nombre descriptivo del producto
  - `categoria`: Categoría a la que pertenece (Entrada, Plato Fuerte, Bebida, Postre)
  - `precio`: Precio en dólares
- **Métodos:** `actualizar_precio()`, `actualizar_categoria()`, `to_dict()`, `__str__()`

### `modelos/usuario.py`
- **Clase Usuario:** Representa un usuario general registrado en el sistema
- **Atributos principales:**
  - `identificacion`: Identificación única del usuario (cédula, pasaporte, etc.)
  - `nombre`: Nombre completo del usuario
  - `correo`: Correo electrónico del usuario
- **Métodos:** `actualizar_correo()`, `actualizar_nombre()`, `to_dict()`, `__str__()`

### `servicios/restaurante.py`
- **Clase Restaurante:** Servicio encargado de administrar todas las operaciones
- **Responsabilidades:**
  - Administrar colecciones de productos y usuarios
  - Realizar operaciones de registro, búsqueda, actualización y eliminación
  - Validar la integridad de datos (evitar duplicados)
  - Proporcionar funcionalidades de consulta (categorías únicas, etc.)
- **Métodos principales:**
  - Productos: `registrar_producto()`, `buscar_producto()`, `actualizar_producto()`, `eliminar_producto()`, `listar_productos()`
  - Usuarios: `registrar_usuario()`, `listar_usuarios()`
  - Utilidades: `obtener_categorias_unicas()`, `obtener_mapeo_opciones()`

### `persistencia_json.py`
- **Clase PersistenciaJSON:** Utilidad para guardar y cargar datos en archivos JSON
- **Métodos principales:**
  - `guardar_productos()`: Guarda productos en `productos.json`
  - `cargar_productos()`: Carga productos desde `productos.json`
  - `guardar_usuarios()`: Guarda usuarios en `usuarios.json`
  - `cargar_usuarios()`: Carga usuarios desde `usuarios.json`
  - `guardar_todo()`: Guarda ambas colecciones
  - `cargar_todo()`: Carga ambas colecciones

### `main.py`
- **Punto de arranque del sistema**
- **Responsabilidades:**
  - Mostrar el menú interactivo
  - Solicitar información del usuario mediante `input()`
  - Crear objetos y delegar operaciones al servicio Restaurante
  - Manejar excepciones y validaciones
  - Coordinar la interacción por consola
- **No modifica directamente las listas internas del servicio**

---

## Estructuras de Datos Implementadas

### 1. **LISTA** (`list`)
**Utilidad:** Administrar colecciones dinámicas de objetos.

**Implementación en el código:**
```python
# En servicios/restaurante.py
self.productos: list[Producto] = []  # Lista de productos
self.usuarios: list[Usuario] = []    # Lista de usuarios
```

**Operaciones realizadas:**
- `append()`: Agregar nuevos productos y usuarios
- `pop()`: Eliminar elementos por índice
- Iteración con `for` para búsquedas y listados
- Generadores con `any()` para validaciones de duplicados

**Funciones implementadas:**
- Registrar, buscar, actualizar, eliminar y listar productos
- Registrar y listar usuarios

---

### 2. **TUPLA** (`tuple`)
**Utilidad:** Representar información que debe mantenerse estable durante la ejecución del programa.

**Implementación en el código:**
```python
# En servicios/restaurante.py
self.opciones_menu: tuple = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir"
)
```

**Características:**
- Define las opciones estables del menú principal
- No puede modificarse durante la ejecución
- Se utiliza en el método `obtener_opciones_validas()` para retornar opciones válidas
- Garantiza la integridad de las opciones del menú

---

### 3. **DICCIONARIO** (`dict`)
**Utilidad:** Mapear relaciones claras de clave → valor.

**Implementación en el código:**
```python
# En servicios/restaurante.py
def obtener_mapeo_opciones(self) -> dict:
    return {
        1: "Registrar producto",
        2: "Buscar producto",
        3: "Actualizar producto",
        4: "Eliminar producto",
        5: "Listar productos",
        6: "Registrar usuario",
        7: "Listar usuarios",
        8: "Mostrar categorías",
        9: "Salir"
    }
```

**Características:**
- Mapea números de opción (clave) con descripciones (valor)
- Facilita la visualización y validación del menú
- Se utiliza en `main.py` para mostrar opciones de forma ordenada
- Proporciona una asociación clara entre opciones y sus funciones

**Uso en main.py:**
```python
mapeo = restaurante.obtener_mapeo_opciones()
for opcion, descripcion in mapeo.items():
    print(f"{opcion}. {descripcion}")
```

**Uso en persistencia:**
Los métodos `to_dict()` de Producto y Usuario convierten objetos a diccionarios para serialización en JSON:
```python
# En modelos/producto.py
def to_dict(self) -> dict:
    return {
        "codigo": self.codigo,
        "nombre": self.nombre,
        "categoria": self.categoria,
        "precio": self.precio
    }
```

---

### 4. **CONJUNTO** (`set`)
**Utilidad:** Obtener información única sin elementos duplicados.

**Implementación en el código:**
```python
# En servicios/restaurante.py
def obtener_categorias_unicas(self) -> set:
    return {producto.categoria for producto in self.productos}
```

**Características:**
- Utiliza comprensión de conjunto para extraer categorías únicas
- Elimina automáticamente categorías duplicadas
- Retorna un conjunto que garantiza unicidad
- Se utiliza en `main.py` para mostrar todas las categorías registradas

**Uso en main.py:**
```python
categorias = restaurante.obtener_categorias_unicas()
for categoria in sorted(categorias):
    print(f"- {categoria}")
```

---

## Funcionalidades Principales

### 1. Gestión de Productos
- ✅ **Registrar producto:** Agregar nuevo producto con validación de duplicados
- ✅ **Buscar producto:** Encontrar producto por código
- ✅ **Actualizar producto:** Modificar nombre, categoría o precio
- ✅ **Eliminar producto:** Remover producto del sistema (con confirmación)
- ✅ **Listar productos:** Ver todos los productos registrados

### 2. Gestión de Usuarios
- ✅ **Registrar usuario:** Agregar nuevo usuario con validación de duplicados
- ✅ **Listar usuarios:** Ver todos los usuarios registrados

### 3. Consultas Especializadas
- ✅ **Mostrar categorías:** Visualizar todas las categorías únicas de productos

### 4. Persistencia de Datos
- ✅ **Guardar datos en JSON:** Exportar productos y usuarios a archivos JSON
- ✅ **Cargar datos desde JSON:** Importar datos previamente guardados
- ✅ **Estructura JSON organizada:** Diccionarios bien estructurados por producto

### 5. Validaciones y Manejo de Errores
- ✅ Prevención de códigos de productos duplicados
- ✅ Prevención de identificaciones de usuarios duplicadas
- ✅ Validación de entrada de datos (números, correos válidos)
- ✅ Manejo de excepciones para evitar que el programa se detenga
- ✅ Confirmación antes de operaciones críticas (eliminar)

---

## Menú Interactivo

```
==================================================
        SISTEMA DE GESTIÓN DE RESTAURANTE
==================================================

--------------------------------------------------
1. Registrar producto
2. Buscar producto
3. Actualizar producto
4. Eliminar producto
5. Listar productos
--------------------------------------------------
6. Registrar usuario
7. Listar usuarios
--------------------------------------------------
8. Mostrar categorías
9. Salir
10. Guardar datos en JSON
11. Cargar datos desde JSON
--------------------------------------------------
```

---

## Instrucciones de Ejecución

### Requisitos
- Python 3.8 o superior
- No se requieren librerías externas (se usa `json` que es parte de la librería estándar)

### Pasos para ejecutar

1. **Navegar a la carpeta del proyecto:**
   ```bash
   cd C:\Users\Samuel\PycharmProjects\Samuel_Bonilla_TI\Semana9\restaurante_app
   ```

2. **Ejecutar el programa:**
   ```bash
   python main.py
   ```

3. **Interactuar con el menú:**
   - Seleccionar una opción ingresando el número correspondiente
   - Seguir las indicaciones para registrar, buscar, actualizar o eliminar datos
   - El programa permanecerá en ejecución hasta seleccionar la opción "9. Salir"

### Guardar y Cargar Datos

- **Opción 10:** Guarda todos los productos y usuarios en archivos JSON en la carpeta `datos/`
- **Opción 11:** Carga los datos guardados previamente
- Al iniciar el programa, automáticamente intenta cargar datos previos. Si no existen, carga datos de ejemplo

---

## Ejemplo de Uso

```
SISTEMA DE GESTIÓN DE RESTAURANTE
Bienvenido a La Sazón del Buen Vivir

--- Buscando datos guardados previos ---
✔ Datos previos cargados exitosamente.

--------------------------------------------------
1. Registrar producto
2. Buscar producto
...
11. Cargar datos desde JSON
--------------------------------------------------
Seleccione una opción (1-11): 5

--- LISTADO DE PRODUCTOS ---
1. [P001] Maito de Pescado (Plato Fuerte) - $12.50
2. [P002] Chontacuro Asado (Entrada) - $4.00
3. [P003] Guayusa Helada (Bebida) - $1.50
4. [P004] Tiramisú (Postre) - $3.50
```

### Ejemplo de Archivo JSON Generado

**productos.json:**
```json
[
  {
    "codigo": "P001",
    "nombre": "Maito de Pescado",
    "categoria": "Plato Fuerte",
    "precio": 12.5
  },
  {
    "codigo": "P002",
    "nombre": "Chontacuro Asado",
    "categoria": "Entrada",
    "precio": 4.0
  },
  {
    "codigo": "P003",
    "nombre": "Guayusa Helada",
    "categoria": "Bebida",
    "precio": 1.5
  },
  {
    "codigo": "P004",
    "nombre": "Tiramisú",
    "categoria": "Postre",
    "precio": 3.5
  }
]
```

---

## Análisis de Estructuras de Datos

### ¿Por qué usar LISTA para colecciones?
Las listas son estructuras dinámicas que permiten agregar, eliminar y modificar elementos durante la ejecución. Son ideales para mantener colecciones de productos y usuarios que cambian con el tiempo.

### ¿Por qué usar TUPLA para opciones del menú?
Las tuplas garantizan que las opciones disponibles no cambien accidentalmente. Un menú debe ser estable durante toda la ejecución del programa, lo que hace de las tuplas la opción perfecta.

### ¿Por qué usar DICCIONARIO para mapeo de opciones?
Un diccionario proporciona una relación clara entre números de opción y descripciones. Facilita tanto la visualización como la validación de entrada, evitando errores. También permite convertir objetos a diccionarios para serialización en JSON.

### ¿Por qué usar CONJUNTO para categorías únicas?
Un conjunto elimina automáticamente duplicados, lo que es exactamente lo que necesitamos para mostrar las categorías sin repeticiones. Esto es más eficiente y elegante que iterar manualmente.

---

## Importancia de Seleccionar la Estructura de Datos Correcta

La selección adecuada de estructuras de datos es crucial en programación porque:

1. **Eficiencia:** Cada estructura tiene características de rendimiento diferentes. Usar la correcta optimiza la velocidad.

2. **Claridad:** Una estructura apropiada hace el código más legible y mantenible.

3. **Integridad de Datos:** Algunas estructuras, como las tuplas, protegen datos contra cambios accidentales.

4. **Funcionalidad:** Ciertos problemas se resuelven naturalmente con ciertas estructuras (ej: eliminar duplicados con conjuntos).

5. **Mantenibilidad:** El código que usa estructuras apropiadas es más fácil de entender y modificar.

6. **Serialización:** Los diccionarios son ideales para convertir objetos a formatos como JSON.

En este proyecto:
- **Listas** permiten gestionar dinámicamente productos y usuarios
- **Tuplas** garantizan la estabilidad del menú
- **Diccionarios** facilitan la navegación del menú y la serialización de datos
- **Conjuntos** eliminan duplicados de categorías automáticamente

Esta combinación crea un sistema robusto, eficiente y fácil de mantener.

---

## Validaciones y Manejo de Errores

El sistema implementa validaciones en múltiples niveles:

1. **Nivel de entrada:** Valida que los datos no estén vacíos y sean del tipo correcto
2. **Nivel de servicio:** Verifica duplicados y consistencia de datos
3. **Nivel de interfaz:** Captura excepciones y muestra mensajes claros al usuario
4. **Confirmación:** Solicita confirmación antes de operaciones irreversibles

---

## Convenciones de Código

- ✅ Nombres de clases en PascalCase: `Producto`, `Usuario`, `Restaurante`, `PersistenciaJSON`
- ✅ Nombres de métodos y variables en snake_case: `registrar_producto()`, `usuario_existe`
- ✅ Anotaciones de tipos en todos los métodos y parámetros
- ✅ Docstrings en todas las clases y métodos
- ✅ Comentarios solo cuando es necesario clarificar lógica compleja
- ✅ Separación clara de responsabilidades

---

## Archivos Generados

```
restaurante_app/
├── modelos/
│   ├── __init__.py           (0 bytes)
│   ├── producto.py           (2,233 bytes)
│   └── usuario.py            (2,180 bytes)
├── servicios/
│   ├── __init__.py           (0 bytes)
│   └── restaurante.py        (7,425 bytes)
├── main.py                   (11,188 bytes)
├── persistencia_json.py      (5,933 bytes)
└── README.md                 (este archivo)
```

**Total:** 7 archivos Python, ~29KB de código

---

## Notas Importantes

- El sistema fue desarrollado siguiendo el patrón MVC (Modelo-Vista-Controlador)
- Los datos se persisten en JSON pero no en una base de datos tradicional
- El programa carga automáticamente datos previos al iniciar
- Todas las validaciones son amigables y muestran mensajes de error claros
- El código es completamente modular y fácil de extender

---

## Conclusión

Este proyecto demuestra la importancia de seleccionar y utilizar las estructuras de datos correctas para resolver problemas reales. La combinación de listas, tuplas, diccionarios y conjuntos crea un sistema de gestión de restaurante funcional, mantenible y escalable.

La arquitectura modular permite que el proyecto evolucione en futuras semanas sin problemas, manteniendo siempre la separación clara entre modelos, servicios e interfaz de usuario. La adición de persistencia en JSON muestra cómo se pueden expandir las capacidades del sistema usando las mismas estructuras de datos de forma práctica.

---

**Estado:** Completado ✅  
**Fecha de entrega:** 2026-08-16  
**Características extras:** Persistencia de datos en JSON, carga automática de datos previos


---

## Responsabilidades de Componentes

### `modelos/producto.py`
- **Clase Producto:** Representa un producto disponible en el restaurante
- **Atributos principales:**
  - `codigo`: Identificador único del producto (no puede duplicarse)
  - `nombre`: Nombre descriptivo del producto
  - `categoria`: Categoría a la que pertenece (Entrada, Plato Fuerte, Bebida, Postre)
  - `precio`: Precio en dólares
- **Métodos:** `actualizar_precio()`, `actualizar_categoria()`, `to_dict()`, `__str__()`

### `modelos/usuario.py`
- **Clase Usuario:** Representa un usuario general registrado en el sistema
- **Atributos principales:**
  - `identificacion`: Identificación única del usuario (cédula, pasaporte, etc.)
  - `nombre`: Nombre completo del usuario
  - `correo`: Correo electrónico del usuario
- **Métodos:** `actualizar_correo()`, `actualizar_nombre()`, `to_dict()`, `__str__()`

### `servicios/restaurante.py`
- **Clase Restaurante:** Servicio encargado de administrar todas las operaciones
- **Responsabilidades:**
  - Administrar colecciones de productos y usuarios
  - Realizar operaciones de registro, búsqueda, actualización y eliminación
  - Validar la integridad de datos (evitar duplicados)
  - Proporcionar funcionalidades de consulta (categorías únicas, etc.)
- **Métodos principales:**
  - Productos: `registrar_producto()`, `buscar_producto()`, `actualizar_producto()`, `eliminar_producto()`, `listar_productos()`
  - Usuarios: `registrar_usuario()`, `listar_usuarios()`
  - Utilidades: `obtener_categorias_unicas()`, `obtener_mapeo_opciones()`

### `main.py`
- **Punto de arranque del sistema**
- **Responsabilidades:**
  - Mostrar el menú interactivo
  - Solicitar información del usuario mediante `input()`
  - Crear objetos y delegar operaciones al servicio Restaurante
  - Manejar excepciones y validaciones
  - Coordinar la interacción por consola
- **No modifica directamente las listas internas del servicio**

---

## Estructuras de Datos Implementadas

### 1. **LISTA** (`list`)
**Utilidad:** Administrar colecciones dinámicas de objetos.

**Implementación en el código:**
```python
# En servicios/restaurante.py
self.productos: list[Producto] = []  # Lista de productos
self.usuarios: list[Usuario] = []    # Lista de usuarios
```

**Operaciones realizadas:**
- `append()`: Agregar nuevos productos y usuarios
- `pop()`: Eliminar elementos por índice
- Iteración con `for` para búsquedas y listados
- Generadores con `any()` para validaciones de duplicados

**Funciones implementadas:**
- Registrar, buscar, actualizar, eliminar y listar productos
- Registrar y listar usuarios

---

### 2. **TUPLA** (`tuple`)
**Utilidad:** Representar información que debe mantenerse estable durante la ejecución del programa.

**Implementación en el código:**
```python
# En servicios/restaurante.py
self.opciones_menu: tuple = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir"
)
```

**Características:**
- Define las opciones estables del menú principal
- No puede modificarse durante la ejecución
- Se utiliza en el método `obtener_opciones_validas()` para retornar opciones válidas
- Garantiza la integridad de las opciones del menú

---

### 3. **DICCIONARIO** (`dict`)
**Utilidad:** Mapear relaciones claras de clave → valor.

**Implementación en el código:**
```python
# En servicios/restaurante.py
def obtener_mapeo_opciones(self) -> dict:
    return {
        1: "Registrar producto",
        2: "Buscar producto",
        3: "Actualizar producto",
        4: "Eliminar producto",
        5: "Listar productos",
        6: "Registrar usuario",
        7: "Listar usuarios",
        8: "Mostrar categorías",
        9: "Salir"
    }
```

**Características:**
- Mapea números de opción (clave) con descripciones (valor)
- Facilita la visualización y validación del menú
- Se utiliza en `main.py` para mostrar opciones de forma ordenada
- Proporciona una asociación clara entre opciones y sus funciones

**Uso en main.py:**
```python
mapeo = restaurante.obtener_mapeo_opciones()
for opcion, descripcion in mapeo.items():
    print(f"{opcion}. {descripcion}")
```

---

### 4. **CONJUNTO** (`set`)
**Utilidad:** Obtener información única sin elementos duplicados.

**Implementación en el código:**
```python
# En servicios/restaurante.py
def obtener_categorias_unicas(self) -> set:
    return {producto.categoria for producto in self.productos}
```

**Características:**
- Utiliza comprensión de conjunto para extraer categorías únicas
- Elimina automáticamente categorías duplicadas
- Retorna un conjunto que garantiza unicidad
- Se utiliza en `main.py` para mostrar todas las categorías registradas

**Uso en main.py:**
```python
categorias = restaurante.obtener_categorias_unicas()
for categoria in sorted(categorias):
    print(f"- {categoria}")
```

---

## Funcionalidades Principales

### 1. Gestión de Productos
- ✅ **Registrar producto:** Agregar nuevo producto con validación de duplicados
- ✅ **Buscar producto:** Encontrar producto por código
- ✅ **Actualizar producto:** Modificar nombre, categoría o precio
- ✅ **Eliminar producto:** Remover producto del sistema (con confirmación)
- ✅ **Listar productos:** Ver todos los productos registrados

### 2. Gestión de Usuarios
- ✅ **Registrar usuario:** Agregar nuevo usuario con validación de duplicados
- ✅ **Listar usuarios:** Ver todos los usuarios registrados

### 3. Consultas Especializadas
- ✅ **Mostrar categorías:** Visualizar todas las categorías únicas de productos

### 4. Validaciones y Manejo de Errores
- ✅ Prevención de códigos de productos duplicados
- ✅ Prevención de identificaciones de usuarios duplicadas
- ✅ Validación de entrada de datos (números, correos válidos)
- ✅ Manejo de excepciones para evitar que el programa se detenga
- ✅ Confirmación antes de operaciones críticas (eliminar)

---

## Menú Interactivo

```
==================================================
        SISTEMA DE GESTIÓN DE RESTAURANTE
==================================================

--------------------------------------------------
1. Registrar producto
2. Buscar producto
3. Actualizar producto
4. Eliminar producto
5. Listar productos
--------------------------------------------------
6. Registrar usuario
7. Listar usuarios
--------------------------------------------------
8. Mostrar categorías
9. Salir
--------------------------------------------------
```

---

## Instrucciones de Ejecución

### Requisitos
- Python 3.8 o superior

### Pasos para ejecutar

1. **Navegar a la carpeta del proyecto:**
   ```bash
   cd C:\Users\Samuel\PycharmProjects\Samuel_Bonilla_TI\Semana9\restaurante_app
   ```

2. **Ejecutar el programa:**
   ```bash
   python main.py
   ```

3. **Interactuar con el menú:**
   - Seleccionar una opción ingresando el número correspondiente
   - Seguir las indicaciones para registrar, buscar, actualizar o eliminar datos
   - El programa permanecerá en ejecución hasta seleccionar la opción "9. Salir"

---

## Ejemplo de Uso

```
SISTEMA DE GESTIÓN DE RESTAURANTE
Bienvenido a La Sazón del Buen Vivir

--- Inicializando con datos de ejemplo ---
✔ Datos de ejemplo cargados.

--------------------------------------------------
1. Registrar producto
2. Buscar producto
...
9. Salir
--------------------------------------------------
Seleccione una opción (1-9): 5

--- LISTADO DE PRODUCTOS ---
1. [P001] Maito de Pescado (Plato Fuerte) - $12.50
2. [P002] Chontacuro Asado (Entrada) - $4.00
3. [P003] Guayusa Helada (Bebida) - $1.50
4. [P004] Tiramisú (Postre) - $3.50
```

---

## Análisis de Estructuras de Datos

### ¿Por qué usar LISTA para colecciones?
Las listas son estructuras dinámicas que permiten agregar, eliminar y modificar elementos durante la ejecución. Son ideales para mantener colecciones de productos y usuarios que cambian con el tiempo.

### ¿Por qué usar TUPLA para opciones del menú?
Las tuplas garantizan que las opciones disponibles no cambien accidentalmente. Un menú debe ser estable durante toda la ejecución del programa, lo que hace de las tuplas la opción perfecta.

### ¿Por qué usar DICCIONARIO para mapeo de opciones?
Un diccionario proporciona una relación clara entre números de opción y descripciones. Facilita tanto la visualización como la validación de entrada, evitando errores.

### ¿Por qué usar CONJUNTO para categorías únicas?
Un conjunto elimina automáticamente duplicados, lo que es exactamente lo que necesitamos para mostrar las categorías sin repeticiones. Esto es más eficiente y elegante que iterar manualmente.

---

## Importancia de Seleccionar la Estructura de Datos Correcta

La selección adecuada de estructuras de datos es crucial en programación porque:

1. **Eficiencia:** Cada estructura tiene características de rendimiento diferentes. Usar la correcta optimiza la velocidad.

2. **Claridad:** Una estructura apropiada hace el código más legible y mantenible.

3. **Integridad de Datos:** Algunas estructuras, como las tuplas, protegen datos contra cambios accidentales.

4. **Funcionalidad:** Ciertos problemas se resuelven naturalmente con ciertas estructuras (ej: eliminar duplicados con conjuntos).

5. **Mantenibilidad:** El código que usa estructuras apropiadas es más fácil de entender y modificar.

En este proyecto:
- **Listas** permiten gestionar dinámicamente productos y usuarios
- **Tuplas** garantizan la estabilidad del menú
- **Diccionarios** facilitan la navegación del menú
- **Conjuntos** eliminan duplicados de categorías automáticamente

Esta combinación crea un sistema robusto, eficiente y fácil de mantener.

---

## Validaciones y Manejo de Errores

El sistema implementa validaciones en múltiples niveles:

1. **Nivel de entrada:** Valida que los datos no estén vacíos y sean del tipo correcto
2. **Nivel de servicio:** Verifica duplicados y consistencia de datos
3. **Nivel de interfaz:** Captura excepciones y muestra mensajes claros al usuario
4. **Confirmación:** Solicita confirmación antes de operaciones irreversibles

---

## Convenciones de Código

- ✅ Nombres de clases en PascalCase: `Producto`, `Usuario`, `Restaurante`
- ✅ Nombres de métodos y variables en snake_case: `registrar_producto()`, `usuario_existe`
- ✅ Anotaciones de tipos en todos los métodos y parámetros
- ✅ Docstrings en todas las clases y métodos
- ✅ Comentarios solo cuando es necesario clarificar lógica compleja
- ✅ Separación clara de responsabilidades

---

## Archivos Generados

```
restaurante_app/
├── modelos/
│   ├── __init__.py           (0 bytes)
│   ├── producto.py           (2,221 bytes)
│   └── usuario.py            (2,168 bytes)
├── servicios/
│   ├── __init__.py           (0 bytes)
│   └── restaurante.py        (7,376 bytes)
├── main.py                   (11,052 bytes)
└── README.md                 (este archivo)
```

**Total:** 5 archivos Python, ~23KB de código

---

## Conclusión

Este proyecto demuestra la importancia de seleccionar y utilizar las estructuras de datos correctas para resolver problemas reales. La combinación de listas, tuplas, diccionarios y conjuntos crea un sistema de gestión de restaurante funcional, mantenible y escalable.

La arquitectura modular permite que el proyecto evolucione en futuras semanas sin problemas, manteniendo siempre la separación clara entre modelos, servicios e interfaz de usuario.

---

**Estado:** Completado ✅  
**Fecha de entrega:** 2026-08-16
