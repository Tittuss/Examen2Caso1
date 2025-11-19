from datos.repositorio import Repositorio
from negocio.gestor_reservas import GestorReservas

def main():
    # Dependencias
    repo = Repositorio()
    gestor = GestorReservas(repo)

    while True:
        print("\n--- SISTEMA DE RESERVAS ---")
        print("1. Ver mesas disponibles")
        print("2. Crear Reserva")
        print("3. Listar Reservas (con detalle)")
        print("4. Consultar disponibilidad específica")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- Mesas ---")
            for m in gestor.listar_mesas():
                print(m)

        elif opcion == "2":
            try:
                id_mesa = int(input("ID de Mesa: "))
                cliente = input("Nombre Cliente: ")
                fecha = input("Fecha (DD/MM/AAAA): ")
                hora = input("Hora (HH:MM): ")
                
                mensaje = gestor.crear_reserva(id_mesa, cliente, fecha, hora)
                print(f"\n>> {mensaje}")
            except ValueError:
                print("\n>> Error: El ID de la mesa debe ser un número.")

        elif opcion == "3":
            print("\n--- Detalle de Reservas ---")
            lista = gestor.listar_reservas_detalle()
            if not lista:
                print("No hay reservas registradas.")
            for item in lista:
                print(item)

        elif opcion == "4":
            try:
                id_mesa = int(input("Ingrese ID de Mesa a consultar: "))
                disponible, _ = gestor.verificar_disponibilidad(id_mesa)
                estado = "DISPONIBLE" if disponible else "NO DISPONIBLE / OCUPADA"
                print(f"\n>> La Mesa {id_mesa} está {estado}.")
            except ValueError:
                print("\n>> Error: Ingrese un número válido.")

        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()