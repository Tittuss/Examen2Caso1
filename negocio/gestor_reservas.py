from modelos.reserva import Reserva

class GestorReservas:
    def __init__(self, repositorio):
        self.repo = repositorio

    # Buscar si una mesa está disponible
    def verificar_disponibilidad(self, id_mesa):
        mesa = self.repo.obtener_mesa_por_id(id_mesa)
        if mesa and mesa.estado == "Libre":
            return True, mesa
        return False, None

    #Crear CrearReserva
    def crear_reserva(self, id_mesa, cliente, fecha, hora):
        disponible, mesa = self.verificar_disponibilidad(id_mesa)
        
        if not disponible:
            return "Error: La mesa no existe o ya está ocupada."

        nueva_reserva = Reserva(None, id_mesa, cliente, fecha, hora)
        
        self.repo.guardar_reserva(nueva_reserva)
        self.repo.actualizar_estado_mesa(id_mesa, "Ocupada")
        
        return f"Éxito: Reserva creada para {cliente} en Mesa {id_mesa}."

    # Listar reservas con detalle
    def listar_reservas_detalle(self):
        reservas = self.repo.obtener_todas_las_reservas()
        resultado = []
        
        for res in reservas:
            mesa = self.repo.obtener_mesa_por_id(res.id_mesa)
            info = (f"Reserva #{res.id} | Cliente: {res.cliente} | "
                    f"Fecha: {res.fecha} {res.hora} | "
                    f"Mesa: {mesa.id} (Cap: {mesa.capacidad})")
            resultado.append(info)
            
        return resultado
    
    def listar_mesas(self):
        # mesasdisponibles en la consola
        return [str(m) for m in self.repo.obtener_todas_las_mesas()]