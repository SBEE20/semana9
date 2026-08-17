import json
from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante
from pathlib import Path


class PersistenciaJSON:
    """Utilidad para guardar y cargar datos del restaurante en archivos JSON.
    
    Esta clase demuestra cómo se podría expandir el proyecto para
    persistir datos usando diccionarios y JSON.
    """

    def __init__(self, directorio: str = "datos") -> None:
        """Inicializa la utilidad de persistencia.
        
        Args:
            directorio: Directorio donde se guardarán los archivos JSON
        """
        self.directorio = Path(directorio)
        self.directorio.mkdir(exist_ok=True)
        self.archivo_productos = self.directorio / "productos.json"
        self.archivo_usuarios = self.directorio / "usuarios.json"

    def guardar_productos(self, restaurante: Restaurante) -> bool:
        """Guarda los productos del restaurante en un archivo JSON.
        
        Args:
            restaurante: Instancia del Restaurante
            
        Returns:
            True si se guardó exitosamente, False en caso contrario
        """
        try:
            productos = restaurante.listar_productos()
            datos = [p.to_dict() for p in productos]
            
            with open(self.archivo_productos, 'w', encoding='utf-8') as f:
                json.dump(datos, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error al guardar productos: {e}")
            return False

    def cargar_productos(self, restaurante: Restaurante) -> bool:
        """Carga productos desde un archivo JSON al restaurante.
        
        Args:
            restaurante: Instancia del Restaurante
            
        Returns:
            True si se cargó exitosamente, False en caso contrario
        """
        try:
            if not self.archivo_productos.exists():
                return False
            
            with open(self.archivo_productos, 'r', encoding='utf-8') as f:
                datos = json.load(f)
            
            for producto_dict in datos:
                restaurante.registrar_producto(
                    producto_dict['codigo'],
                    producto_dict['nombre'],
                    producto_dict['categoria'],
                    producto_dict['precio']
                )
            
            return True
        except Exception as e:
            print(f"Error al cargar productos: {e}")
            return False

    def guardar_usuarios(self, restaurante: Restaurante) -> bool:
        """Guarda los usuarios del restaurante en un archivo JSON.
        
        Args:
            restaurante: Instancia del Restaurante
            
        Returns:
            True si se guardó exitosamente, False en caso contrario
        """
        try:
            usuarios = restaurante.listar_usuarios()
            datos = [u.to_dict() for u in usuarios]
            
            with open(self.archivo_usuarios, 'w', encoding='utf-8') as f:
                json.dump(datos, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error al guardar usuarios: {e}")
            return False

    def cargar_usuarios(self, restaurante: Restaurante) -> bool:
        """Carga usuarios desde un archivo JSON al restaurante.
        
        Args:
            restaurante: Instancia del Restaurante
            
        Returns:
            True si se cargó exitosamente, False en caso contrario
        """
        try:
            if not self.archivo_usuarios.exists():
                return False
            
            with open(self.archivo_usuarios, 'r', encoding='utf-8') as f:
                datos = json.load(f)
            
            for usuario_dict in datos:
                restaurante.registrar_usuario(
                    usuario_dict['identificacion'],
                    usuario_dict['nombre'],
                    usuario_dict['correo']
                )
            
            return True
        except Exception as e:
            print(f"Error al cargar usuarios: {e}")
            return False

    def guardar_todo(self, restaurante: Restaurante) -> bool:
        """Guarda todos los datos (productos y usuarios).
        
        Args:
            restaurante: Instancia del Restaurante
            
        Returns:
            True si ambos se guardaron exitosamente
        """
        return self.guardar_productos(restaurante) and self.guardar_usuarios(restaurante)

    def cargar_todo(self, restaurante: Restaurante) -> bool:
        """Carga todos los datos (productos y usuarios).
        
        Args:
            restaurante: Instancia del Restaurante
            
        Returns:
            True si ambos se cargaron exitosamente
        """
        return self.cargar_productos(restaurante) and self.cargar_usuarios(restaurante)

    def mostrar_estructura_json(self) -> None:
        """Muestra la estructura de los archivos JSON generados."""
        print("\n--- ESTRUCTURA DE DATOS EN JSON ---")
        
        if self.archivo_productos.exists():
            print(f"\n📄 Archivo: {self.archivo_productos.name}")
            with open(self.archivo_productos, 'r', encoding='utf-8') as f:
                contenido = f.read()
                print(contenido[:200] + "..." if len(contenido) > 200 else contenido)
        
        if self.archivo_usuarios.exists():
            print(f"\n📄 Archivo: {self.archivo_usuarios.name}")
            with open(self.archivo_usuarios, 'r', encoding='utf-8') as f:
                contenido = f.read()
                print(contenido[:200] + "..." if len(contenido) > 200 else contenido)
