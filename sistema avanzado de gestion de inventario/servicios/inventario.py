import os
from modelos.producto import Producto


class Inventario:
    
    # Clase que gestiona la colección de productos.
    

    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}   # {id: Producto}
        self.ids = set()      # conjunto de IDs únicos
        self.cargar_desde_archivo()

    # CARGA DESDE ARCHIVO

    def cargar_desde_archivo(self):
        try:
            if not os.path.exists(self.archivo):
                with open(self.archivo, "w"):
                    pass
                print("Archivo creado automáticamente.")
                return

            with open(self.archivo, "r") as f:
                for linea in f:
                    try:
                        datos = linea.strip().split(",")
                        datos_producto = (
                            datos[0],
                            datos[1],
                            int(datos[2]),
                            float(datos[3])
                        )  # tupla

                        producto = Producto(*datos_producto)

                        self.productos[producto.get_id()] = producto
                        self.ids.add(producto.get_id())

                    except ValueError:
                        print(f"Línea corrupta ignorada: {linea.strip()}")

            print("Inventario cargado correctamente.")

        except Exception as e:
            print(f"Error al cargar archivo: {e}")


    # GUARDAR EN ARCHIVO


    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                for producto in self.productos.values():
                    linea = f"{producto.get_id()},{producto.get_nombre()},{producto.get_cantidad()},{producto.get_precio()}\n"
                    f.write(linea)

            print("Inventario guardado correctamente.")

        except Exception as e:
            print(f"Error al guardar archivo: {e}")


    # OPERACIONES CRUD


    def añadir_producto(self, producto):
        if producto.get_id() in self.ids:
            print("Error: ID ya existente.")
            return

        self.productos[producto.get_id()] = producto
        self.ids.add(producto.get_id())
        self.guardar_en_archivo()
        print("Producto añadido correctamente.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            self.ids.remove(id_producto)
            self.guardar_en_archivo()
            print("Producto eliminado correctamente.")
        else:
            print("Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        producto = self.productos.get(id_producto)

        if producto:
            if nueva_cantidad is not None:
                producto.set_cantidad(nueva_cantidad)

            if nuevo_precio is not None:
                producto.set_precio(nuevo_precio)

            self.guardar_en_archivo()
            print("Producto actualizado correctamente.")
        else:
            print("Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        resultados = [
            producto for producto in self.productos.values()
            if nombre.lower() in producto.get_nombre().lower()
        ]  # lista

        return resultados

    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for producto in self.productos.values():
                print(producto)