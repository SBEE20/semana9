class Usuario:
    """Clase que representa un usuario general registrado en el sistema.
    
    Atributos:
        identificacion: Número de identificación del usuario (cédula, pasaporte, etc.)
        nombre: Nombre completo del usuario
        correo: Correo electrónico del usuario
    """

    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        """Inicializa una instancia de Usuario.
        
        Args:
            identificacion: Identificador único del usuario (no puede estar duplicado)
            nombre: Nombre completo del usuario
            correo: Correo electrónico del usuario
        """
        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    def __str__(self) -> str:
        """Retorna una representación en texto del usuario."""
        return f"[{self.identificacion}] {self.nombre} - {self.correo}"

    def __repr__(self) -> str:
        """Retorna una representación técnica del usuario."""
        return f"Usuario('{self.identificacion}', '{self.nombre}', '{self.correo}')"

    def actualizar_correo(self, nuevo_correo: str) -> None:
        """Actualiza el correo del usuario.
        
        Args:
            nuevo_correo: El nuevo correo electrónico
        """
        if "@" in nuevo_correo:
            self.correo = nuevo_correo
        else:
            raise ValueError("El correo debe ser válido (debe contener @)")

    def actualizar_nombre(self, nuevo_nombre: str) -> None:
        """Actualiza el nombre del usuario.
        
        Args:
            nuevo_nombre: El nuevo nombre del usuario
        """
        if nuevo_nombre.strip():
            self.nombre = nuevo_nombre
        else:
            raise ValueError("El nombre no puede estar vacío")

    def to_dict(self) -> dict:
        """Convierte el usuario a un diccionario.
        
        Returns:
            Diccionario con los datos del usuario
        """
        return {
            "identificacion": self.identificacion,
            "nombre": self.nombre,
            "correo": self.correo
        }
