# Sistema de Menu
# ODVA
from mysql import connector

# Conexión a MySQL
conexion = connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database= "menu"
)
cursor = conexion.cursor()




menu = []
print(" Bienvenido al Sistema de Gestión de Menu\n")
while True:
        print("Seleccione una opción:")
        print("1. Agregar un platillo")
        print("2. Eliminar un Platillo")
        print("3. Mostrar menu de Platillos")
        print("4. Salir")
        opcion = input("Ingrese el número de la opción deseada: ")
        if opcion == "1":
            platillo = input("Ingrese el nombre del Platillo a agregar: ")
            if platillo:
                sql = "INSERT INTO Platillos (nombre) VALUES (%s)"
                valores = (platillo,)
                cursor.execute(sql, valores)
                conexion.commit()
                print(f" platillo '{platillo}' agregado al Menú.\n")
            else:
                print(" No puede agregar un platillo vacío.\n")
        elif opcion == "2":
            platillo = input("Ingrese el nombre del platillo a eliminar: ").strip()
            sql = "DELETE FROM Platillos WHERE nombre = %s"
            valores = (platillo,)
            cursor.execute(sql, valores)
            conexion.commit()
            if cursor.rowcount > 0:
                print(f" platillo '{platillo}' eliminado del Menú.\n")
            else:
                print(f" El Platillo '{platillo}' no se encuentra en el Menú.\n")
        elif opcion == "3":
            cursor.execute("SELECT id, nombre FROM Platillos")
            platillo = cursor.fetchall()
            if len(platillo) == 0:
                print(" El Menú está vacío. No hay platillos registrados.\n")
            else:
                print("\n Menu de platillos:")
                for platillo in menu:
                    print(f"{platillo[0]}. {menu[1]}")
                print()
        elif opcion == "4":
            print(" Gracias por usar el sistema de Menú.")
            break
        else:
            print(" Opción inválida. Ingrese un número del 1 al 4.\n")
cursor.close()
conexion.close()




