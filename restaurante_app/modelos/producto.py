class Producto:
    """Clase que representa un producto disponible en el restaurante.
    
    Atributos:
        codigo: Identificador único del producto (no puede estar duplicado)
        nombre: Nombre del producto
        categoria: Categoría a la que pertenece (Entrada, Plato Fuerte, Bebida, Postre)
        precio: Precio del producto en dólares
    """

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        """Inicializa una instancia de Producto.
        
        Args:
            codigo: Identificador único del producto
            nombre: Nombre descriptivo del producto
            categoria: Categoría del producto
            precio: Precio en dólares
        """
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self) -> str:
        """Retorna una representación en texto del producto."""
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f}"

    def __repr__(self) -> str:
        """Retorna una representación técnica del producto."""
        return f"Producto('{self.codigo}', '{self.nombre}', '{self.categoria}', {self.precio})"

    def actualizar_precio(self, nuevo_precio: float) -> None:
        """Actualiza el precio del producto.
        
        Args:
            nuevo_precio: El nuevo precio en dólares
        """
        if nuevo_precio > 0:
            self.precio = nuevo_precio
        else:
            raise ValueError("El precio debe ser mayor a cero")

    def actualizar_categoria(self, nueva_categoria: str) -> None:
        """Actualiza la categoría del producto.
        
        Args:
            nueva_categoria: La nueva categoría del producto
        """
        self.categoria = nueva_categoria

    def to_dict(self) -> dict:
        """Convierte el producto a un diccionario.
        
        Returns:
            Diccionario con los datos del producto
        """
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio
        }
