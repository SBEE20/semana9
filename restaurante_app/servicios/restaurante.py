from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """Servicio encargado de administrar productos, usuarios y operaciones del restaurante.
    
    Utiliza estructuras de datos:
    - Lista: para almacenar colecciones dinámicas de productos y usuarios
    - Tupla: para definir opciones estables del menú principal
    - Diccionario: para mapear opciones del menú con sus funciones correspondientes
    - Conjunto: para obtener categorías únicas de productos
    """

    def __init__(self, nombre: str) -> None:
        """Inicializa una instancia del Restaurante.
        
        Args:
            nombre: Nombre del restaurante
        """
        self.nombre = nombre
        self.productos: list[Producto] = []  # LISTA: colección dinámica de productos
        self.usuarios: list[Usuario] = []    # LISTA: colección dinámica de usuarios
        
        # TUPLA: opciones estables del menú principal que no cambian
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

    # ==================== OPERACIONES CON PRODUCTOS ====================

    def registrar_producto(self, codigo: str, nombre: str, categoria: str, precio: float) -> bool:
        """Registra un nuevo producto en el restaurante.
        
        Args:
            codigo: Código único del producto
            nombre: Nombre del producto
            categoria: Categoría del producto
            precio: Precio en dólares
            
        Returns:
            True si se registró exitosamente, False si el código ya existe
        """
        if self._producto_existe(codigo):
            return False
        
        nuevo_producto = Producto(codigo, nombre, categoria, precio)
        self.productos.append(nuevo_producto)
        return True

    def _producto_existe(self, codigo: str) -> bool:
        """Verifica si un código de producto ya existe.
        
        Args:
            codigo: Código a verificar
            
        Returns:
            True si existe, False en caso contrario
        """
        return any(p.codigo == codigo for p in self.productos)

    def buscar_producto(self, codigo: str) -> Producto | None:
        """Busca un producto por su código.
        
        Args:
            codigo: Código del producto a buscar
            
        Returns:
            El objeto Producto si se encuentra, None en caso contrario
        """
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_producto(self, codigo: str, nombre: str = None, 
                          categoria: str = None, precio: float = None) -> bool:
        """Actualiza los datos de un producto existente.
        
        Args:
            codigo: Código del producto a actualizar
            nombre: Nuevo nombre (opcional)
            categoria: Nueva categoría (opcional)
            precio: Nuevo precio (opcional)
            
        Returns:
            True si se actualizó exitosamente, False si no existe el producto
        """
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        
        if nombre:
            producto.nombre = nombre
        if categoria:
            producto.actualizar_categoria(categoria)
        if precio and precio > 0:
            producto.actualizar_precio(precio)
        
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        """Elimina un producto del restaurante.
        
        Args:
            codigo: Código del producto a eliminar
            
        Returns:
            True si se eliminó exitosamente, False si no existe
        """
        for i, producto in enumerate(self.productos):
            if producto.codigo == codigo:
                self.productos.pop(i)
                return True
        return False

    def listar_productos(self) -> list[Producto]:
        """Retorna la lista de todos los productos.
        
        Returns:
            Lista de productos registrados
        """
        return self.productos.copy()

    def obtener_categorias_unicas(self) -> set:
        """Obtiene todas las categorías únicas de productos usando un conjunto.
        
        CONJUNTO (set): se utiliza para obtener y mostrar categorías sin duplicados.
        
        Returns:
            Conjunto con las categorías únicas de productos
        """
        return {producto.categoria for producto in self.productos}

    # ==================== OPERACIONES CON USUARIOS ====================

    def registrar_usuario(self, identificacion: str, nombre: str, correo: str) -> bool:
        """Registra un nuevo usuario en el sistema.
        
        Args:
            identificacion: Identificación única del usuario
            nombre: Nombre completo del usuario
            correo: Correo electrónico del usuario
            
        Returns:
            True si se registró exitosamente, False si la identificación ya existe
        """
        if self._usuario_existe(identificacion):
            return False
        
        nuevo_usuario = Usuario(identificacion, nombre, correo)
        self.usuarios.append(nuevo_usuario)
        return True

    def _usuario_existe(self, identificacion: str) -> bool:
        """Verifica si una identificación de usuario ya existe.
        
        Args:
            identificacion: Identificación a verificar
            
        Returns:
            True si existe, False en caso contrario
        """
        return any(u.identificacion == identificacion for u in self.usuarios)

    def listar_usuarios(self) -> list[Usuario]:
        """Retorna la lista de todos los usuarios.
        
        Returns:
            Lista de usuarios registrados
        """
        return self.usuarios.copy()

    # ==================== MENÚ Y MAPEO DE OPCIONES ====================

    def obtener_mapeo_opciones(self) -> dict:
        """Retorna un diccionario que mapea opciones del menú con sus descripciones.
        
        DICCIONARIO (dict): se utiliza para mapear opciones del menú (clave)
        con sus descripciones (valor), creando una relación clara clave → valor.
        
        Returns:
            Diccionario con opciones y descripciones
        """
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

    def obtener_opciones_validas(self) -> tuple:
        """Retorna las opciones válidas del menú como tupla.
        
        Returns:
            Tupla con los números de opciones válidas
        """
        return tuple(self.obtener_mapeo_opciones().keys())
