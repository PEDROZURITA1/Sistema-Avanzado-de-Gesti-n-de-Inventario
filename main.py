from database import DatabaseManager
from models import Inventario, Producto
import os

def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*50)
    print("SISTEMA DE GESTIÓN DE INVENTARIO - LIBRERÍA")
    print("="*50)
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por ID")
    print("5. Buscar producto por nombre")
    print("6. Buscar productos por categoría")
    print("7. Mostrar todos los productos")
    print("8. Mostrar categorías disponibles")
    print("9. Salir")
    print("="*50)

def añadir_producto(inventario):
    """Interfaz para añadir un nuevo producto"""
    print("\n--- AÑADIR NUEVO PRODUCTO ---")
    
    try:
        id = int(input("ID del producto: "))
        if inventario.buscar_por_id(id):
            print("Error: Ya existe un producto con ese ID.")
            return
        
        nombre = input("Nombre: ")
        if inventario.existe_producto_con_nombre(nombre):
            print("Error: Ya existe un producto con ese nombre.")
            return
        
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        categoria = input("Categoría (opcional): ") or None
        autor = input("Autor (opcional): ") or None
        
        producto = Producto(id, nombre, cantidad, precio, categoria, autor)
        inventario.añadir_producto(producto)
        print("¡Producto añadido exitosamente!")
        
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error al añadir producto: {e}")

def eliminar_producto(inventario):
    """Interfaz para eliminar un producto"""
    print("\n--- ELIMINAR PRODUCTO ---")
    
    try:
        id = int(input("ID del producto a eliminar: "))
        producto = inventario.buscar_por_id(id)
        
        if not producto:
            print("Error: No existe un producto con ese ID.")
            return
        
        print("Producto encontrado:")
        print(producto)
        
        confirmacion = input("¿Está seguro de que desea eliminar este producto? (s/n): ")
        if confirmacion.lower() == 's':
            inventario.eliminar_producto(id)
            print("Producto eliminado exitosamente.")
        else:
            print("Operación cancelada.")
            
    except ValueError:
        print("Error: El ID debe ser un número entero.")
    except Exception as e:
        print(f"Error al eliminar producto: {e}")

def actualizar_producto(inventario):
    """Interfaz para actualizar un producto"""
    print("\n--- ACTUALIZAR PRODUCTO ---")
    
    try:
        id = int(input("ID del producto a actualizar: "))
        producto_existente = inventario.buscar_por_id(id)
        
        if not producto_existente:
            print("Error: No existe un producto con ese ID.")
            return
        
        print("Producto actual:")
        print(producto_existente)
        print("\nIngrese los nuevos valores (deje en blanco para mantener el valor actual):")
        
        nombre = input(f"Nuevo nombre [{producto_existente.nombre}]: ") or producto_existente.nombre
        cantidad_str = input(f"Nueva cantidad [{producto_existente.cantidad}]: ")
        cantidad = int(cantidad_str) if cantidad_str else producto_existente.cantidad
        precio_str = input(f"Nuevo precio [{producto_existente.precio}]: ")
        precio = float(precio_str) if precio_str else producto_existente.precio
        categoria = input(f"Nueva categoría [{producto_existente.categoria}]: ") or producto_existente.categoria
        autor = input(f"Nuevo autor [{producto_existente.autor}]: ") or producto_existente.autor
        
        # Verificar si el nuevo nombre ya existe (y no es el mismo producto)
        if (nombre != producto_existente.nombre and 
            inventario.existe_producto_con_nombre(nombre)):
            print("Error: Ya existe otro producto con ese nombre.")
            return
        
        producto_actualizado = Producto(id, nombre, cantidad, precio, categoria, autor)
        inventario.actualizar_producto(producto_actualizado)
        print("Producto actualizado exitosamente!")
        
    except ValueError:
        print("Error: La cantidad debe ser un número entero y el precio un número decimal.")
    except Exception as e:
        print(f"Error al actualizar producto: {e}")

def buscar_por_id(inventario):
    """Interfaz para buscar producto por ID"""
    print("\n--- BUSCAR PRODUCTO POR ID ---")
    
    try:
        id = int(input("ID del producto: "))
        producto = inventario.buscar_por_id(id)
        
        if producto:
            print("\nProducto encontrado:")
            print(producto)
        else:
            print("No se encontró ningún producto con ese ID.")
            
    except ValueError:
        print("Error: El ID debe ser un número entero.")

def buscar_por_nombre(inventario):
    """Interfaz para buscar productos por nombre"""
    print("\n--- BUSCAR PRODUCTOS POR NOMBRE ---")
    
    nombre = input("Nombre (o parte del nombre) a buscar: ")
    resultados = inventario.buscar_por_nombre(nombre)
    
    if resultados:
        print(f"\nSe encontraron {len(resultados)} productos:")
        for producto in resultados:
            print(producto)
    else:
        print("No se encontraron productos con ese nombre.")

def buscar_por_categoria(inventario):
    """Interfaz para buscar productos por categoría"""
    print("\n--- BUSCAR PRODUCTOS POR CATEGORÍA ---")
    
    # Mostrar categorías disponibles
    categorias = inventario.obtener_categorias()
    if categorias:
        print("Categorías disponibles:", ", ".join(categorias))
    else:
        print("No hay categorías disponibles.")
    
    categoria = input("Categoría a buscar: ")
    resultados = inventario.buscar_por_categoria(categoria)
    
    if resultados:
        print(f"\nSe encontraron {len(resultados)} productos en la categoría '{categoria}':")
        for producto in resultados:
            print(producto)
    else:
        print(f"No se encontraron productos en la categoría '{categoria}'.")

def mostrar_todos_productos(inventario):
    """Interfaz para mostrar todos los productos"""
    print("\n--- TODOS LOS PRODUCTOS EN INVENTARIO ---")
    
    productos = inventario.obtener_todos_productos()
    
    if productos:
        print(f"Total de productos: {len(productos)}")
        for producto in productos:
            print(producto)
            
        # Calcular valor total del inventario
        valor_total = sum(p.cantidad * p.precio for p in productos)
        print(f"\nValor total del inventario: ${valor_total:.2f}")
    else:
        print("No hay productos en el inventario.")

def mostrar_categorias(inventario):
    """Interfaz para mostrar categorías disponibles"""
    print("\n--- CATEGORÍAS DISPONIBLES ---")
    
    categorias = inventario.obtener_categorias()
    
    if categorias:
        print("Categorías encontradas:")
        for categoria in categorias:
            productos = inventario.buscar_por_categoria(categoria)
            print(f"- {categoria} ({len(productos)} productos)")
    else:
        print("No hay categorías disponibles.")

def main():
    """Función principal del programa"""
    # Inicializar la base de datos y el inventario
    db_manager = DatabaseManager()
    inventario = Inventario(db_manager)
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            añadir_producto(inventario)
        elif opcion == '2':
            eliminar_producto(inventario)
        elif opcion == '3':
            actualizar_producto(inventario)
        elif opcion == '4':
            buscar_por_id(inventario)
        elif opcion == '5':
            buscar_por_nombre(inventario)
        elif opcion == '6':
            buscar_por_categoria(inventario)
        elif opcion == '7':
            mostrar_todos_productos(inventario)
        elif opcion == '8':
            mostrar_categorias(inventario)
        elif opcion == '9':
            print("¡Gracias por usar el sistema de gestión de inventario!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 9.")
        
        input("\nPresione Enter para continuar...")
        limpiar_pantalla()

if __name__ == "__main__":
    main()