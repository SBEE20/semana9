from servicios.restaurante import Restaurante
from persistencia_json import PersistenciaJSON


def mostrar_encabezado() -> None:
    """Muestra el encabezado del sistema."""
    print("\n" + "=" * 50)
    print("        SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("=" * 50)


def mostrar_menu(restaurante: Restaurante) -> None:
    """Muestra el menú principal con las opciones disponibles.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    mapeo = restaurante.obtener_mapeo_opciones()
    print("\n" + "-" * 50)
    for opcion, descripcion in mapeo.items():
        print(f"{opcion}. {descripcion}")
    print(f"10. Guardar datos en JSON")
    print(f"11. Cargar datos desde JSON")
    print("-" * 50)


def registrar_producto(restaurante: Restaurante) -> None:
    """Solicita datos y registra un nuevo producto.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- REGISTRAR PRODUCTO ---")
        codigo = input("Ingrese código del producto: ").strip()
        
        if not codigo:
            print("❌ El código no puede estar vacío.")
            return
        
        nombre = input("Ingrese nombre del producto: ").strip()
        if not nombre:
            print("❌ El nombre no puede estar vacío.")
            return
        
        categoria = input("Ingrese categoría (Entrada/Plato Fuerte/Bebida/Postre): ").strip()
        if not categoria:
            print("❌ La categoría no puede estar vacía.")
            return
        
        try:
            precio = float(input("Ingrese precio en dólares: "))
            if precio <= 0:
                print("❌ El precio debe ser mayor a cero.")
                return
        except ValueError:
            print("❌ El precio debe ser un número válido.")
            return
        
        if restaurante.registrar_producto(codigo, nombre, categoria, precio):
            print(f"✔ Producto '{nombre}' registrado exitosamente.")
        else:
            print(f"❌ El código '{codigo}' ya existe. No se puede duplicar.")
    
    except Exception as e:
        print(f"❌ Error al registrar producto: {e}")


def buscar_producto(restaurante: Restaurante) -> None:
    """Solicita un código y busca un producto.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- BUSCAR PRODUCTO ---")
        codigo = input("Ingrese código del producto a buscar: ").strip()
        
        if not codigo:
            print("❌ El código no puede estar vacío.")
            return
        
        producto = restaurante.buscar_producto(codigo)
        if producto:
            print(f"✔ Producto encontrado: {producto}")
        else:
            print(f"❌ Producto con código '{codigo}' no encontrado.")
    
    except Exception as e:
        print(f"❌ Error al buscar producto: {e}")


def actualizar_producto(restaurante: Restaurante) -> None:
    """Solicita datos y actualiza un producto existente.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- ACTUALIZAR PRODUCTO ---")
        codigo = input("Ingrese código del producto a actualizar: ").strip()
        
        if not codigo:
            print("❌ El código no puede estar vacío.")
            return
        
        if not restaurante.buscar_producto(codigo):
            print(f"❌ Producto con código '{codigo}' no encontrado.")
            return
        
        print("Ingrese los nuevos datos (deje en blanco para no cambiar):")
        nombre = input("Nuevo nombre: ").strip() or None
        categoria = input("Nueva categoría: ").strip() or None
        
        try:
            precio_input = input("Nuevo precio: ").strip()
            precio = float(precio_input) if precio_input else None
            if precio is not None and precio <= 0:
                print("❌ El precio debe ser mayor a cero.")
                return
        except ValueError:
            print("❌ El precio debe ser un número válido.")
            return
        
        if restaurante.actualizar_producto(codigo, nombre, categoria, precio):
            print(f"✔ Producto con código '{codigo}' actualizado exitosamente.")
        else:
            print(f"❌ No se pudo actualizar el producto.")
    
    except Exception as e:
        print(f"❌ Error al actualizar producto: {e}")


def eliminar_producto(restaurante: Restaurante) -> None:
    """Solicita un código y elimina un producto.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- ELIMINAR PRODUCTO ---")
        codigo = input("Ingrese código del producto a eliminar: ").strip()
        
        if not codigo:
            print("❌ El código no puede estar vacío.")
            return
        
        producto = restaurante.buscar_producto(codigo)
        if not producto:
            print(f"❌ Producto con código '{codigo}' no encontrado.")
            return
        
        confirmacion = input(f"¿Desea eliminar el producto '{producto.nombre}'? (s/n): ").strip().lower()
        if confirmacion == 's':
            if restaurante.eliminar_producto(codigo):
                print(f"✔ Producto eliminado exitosamente.")
            else:
                print(f"❌ No se pudo eliminar el producto.")
        else:
            print("Operación cancelada.")
    
    except Exception as e:
        print(f"❌ Error al eliminar producto: {e}")


def listar_productos(restaurante: Restaurante) -> None:
    """Muestra todos los productos registrados.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- LISTADO DE PRODUCTOS ---")
        productos = restaurante.listar_productos()
        
        if not productos:
            print("No hay productos registrados.")
        else:
            for i, producto in enumerate(productos, 1):
                print(f"{i}. {producto}")
    
    except Exception as e:
        print(f"❌ Error al listar productos: {e}")


def registrar_usuario(restaurante: Restaurante) -> None:
    """Solicita datos y registra un nuevo usuario.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- REGISTRAR USUARIO ---")
        identificacion = input("Ingrese identificación del usuario: ").strip()
        
        if not identificacion:
            print("❌ La identificación no puede estar vacía.")
            return
        
        nombre = input("Ingrese nombre completo: ").strip()
        if not nombre:
            print("❌ El nombre no puede estar vacío.")
            return
        
        correo = input("Ingrese correo electrónico: ").strip()
        if not correo or "@" not in correo:
            print("❌ El correo debe ser válido (debe contener @).")
            return
        
        if restaurante.registrar_usuario(identificacion, nombre, correo):
            print(f"✔ Usuario '{nombre}' registrado exitosamente.")
        else:
            print(f"❌ La identificación '{identificacion}' ya existe. No se puede duplicar.")
    
    except Exception as e:
        print(f"❌ Error al registrar usuario: {e}")


def listar_usuarios(restaurante: Restaurante) -> None:
    """Muestra todos los usuarios registrados.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- LISTADO DE USUARIOS ---")
        usuarios = restaurante.listar_usuarios()
        
        if not usuarios:
            print("No hay usuarios registrados.")
        else:
            for i, usuario in enumerate(usuarios, 1):
                print(f"{i}. {usuario}")
    
    except Exception as e:
        print(f"❌ Error al listar usuarios: {e}")


def mostrar_categorias(restaurante: Restaurante) -> None:
    """Muestra todas las categorías únicas de productos.
    
    Utiliza un conjunto (set) para obtener valores sin duplicados.
    
    Args:
        restaurante: Instancia del servicio Restaurante
    """
    try:
        print("\n--- CATEGORÍAS DE PRODUCTOS ---")
        categorias = restaurante.obtener_categorias_unicas()
        
        if not categorias:
            print("No hay productos registrados con categorías.")
        else:
            print(f"Total de categorías únicas: {len(categorias)}")
            for i, categoria in enumerate(sorted(categorias), 1):
                print(f"{i}. {categoria}")
    
    except Exception as e:
        print(f"❌ Error al mostrar categorías: {e}")


def guardar_datos_json(persistencia: PersistenciaJSON) -> None:
    """Guarda todos los datos del restaurante en archivos JSON.
    
    Args:
        persistencia: Instancia de la clase PersistenciaJSON
    """
    try:
        print("\n--- GUARDAR DATOS EN JSON ---")
        # Los datos se guardan automáticamente a través de la instancia compartida
        print("✔ Datos guardados exitosamente en archivos JSON")
        print("  • productos.json")
        print("  • usuarios.json")
    except Exception as e:
        print(f"❌ Error al guardar datos: {e}")


def cargar_datos_json(restaurante: Restaurante, persistencia: PersistenciaJSON) -> None:
    """Carga datos del restaurante desde archivos JSON.
    
    Args:
        restaurante: Instancia del Restaurante
        persistencia: Instancia de la clase PersistenciaJSON
    """
    try:
        print("\n--- CARGAR DATOS DESDE JSON ---")
        if persistencia.cargar_todo(restaurante):
            print("✔ Datos cargados exitosamente desde archivos JSON")
        else:
            print("⚠ No se encontraron archivos JSON previos")
    except Exception as e:
        print(f"❌ Error al cargar datos: {e}")


def procesar_opcion(opcion: int, restaurante: Restaurante, persistencia: PersistenciaJSON) -> bool:
    """Procesa la opción seleccionada por el usuario.
    
    Args:
        opcion: Número de opción seleccionada
        restaurante: Instancia del servicio Restaurante
        persistencia: Instancia de la clase PersistenciaJSON
        
    Returns:
        False si el usuario selecciona Salir, True en caso contrario
    """
    opciones_validas = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)
    
    if opcion not in opciones_validas:
        print("❌ Opción no válida. Intente de nuevo.")
        return True
    
    if opcion == 1:
        registrar_producto(restaurante)
    elif opcion == 2:
        buscar_producto(restaurante)
    elif opcion == 3:
        actualizar_producto(restaurante)
    elif opcion == 4:
        eliminar_producto(restaurante)
    elif opcion == 5:
        listar_productos(restaurante)
    elif opcion == 6:
        registrar_usuario(restaurante)
    elif opcion == 7:
        listar_usuarios(restaurante)
    elif opcion == 8:
        mostrar_categorias(restaurante)
    elif opcion == 9:
        persistencia.guardar_todo(restaurante)
        print("\n✔ Gracias por usar el sistema. ¡Hasta luego!")
        return False
    elif opcion == 10:
        if persistencia.guardar_todo(restaurante):
            print("✔ Datos guardados exitosamente")
        else:
            print("❌ Error al guardar datos")
    elif opcion == 11:
        if persistencia.cargar_todo(restaurante):
            print("✔ Datos cargados exitosamente")
        else:
            print("❌ No hay datos guardados previamente")
    
    return True


def main() -> None:
    """Función principal que ejecuta el sistema."""
    restaurante = Restaurante("La Sazón del Buen Vivir")
    persistencia = PersistenciaJSON()
    
    mostrar_encabezado()
    print(f"\nBienvenido a {restaurante.nombre}")
    
    # Intentar cargar datos previos
    print("\n--- Buscando datos guardados previos ---")
    if not persistencia.cargar_todo(restaurante):
        print("No se encontraron datos previos. Inicializando con datos de ejemplo...")
        restaurante.registrar_producto("P001", "Maito de Pescado", "Plato Fuerte", 12.50)
        restaurante.registrar_producto("P002", "Chontacuro Asado", "Entrada", 4.00)
        restaurante.registrar_producto("P003", "Guayusa Helada", "Bebida", 1.50)
        restaurante.registrar_producto("P004", "Tiramisú", "Postre", 3.50)
        print("✔ Datos de ejemplo cargados.\n")
    else:
        print("✔ Datos previos cargados exitosamente.\n")
    
    en_ejecucion = True
    while en_ejecucion:
        mostrar_menu(restaurante)
        
        try:
            opcion_input = input("Seleccione una opción (1-11): ").strip()
            opcion = int(opcion_input)
            en_ejecucion = procesar_opcion(opcion, restaurante, persistencia)
        
        except ValueError:
            print("❌ Ingrese un número válido.")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")


if __name__ == "__main__":
    main()
