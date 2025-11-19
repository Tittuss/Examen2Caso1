from modelos.mesa import Mesa

class Repositorio:
    def __init__(self):
        #simulacion de bd
        self.mesas = [
            Mesa(1, 2, "Libre"),
            Mesa(2, 4, "Ocupada"),
            Mesa(3, 6, "Libre")
        ]
        self.reservas = []
        self.contador_reserva_id = 1

    def obtener_todas_las_mesas(self):
        return self.mesas

    def obtener_mesa_por_id(self, id_mesa):
        for mesa in self.mesas:
            if mesa.id == id_mesa:
                return mesa
        return None

    def guardar_reserva(self, reserva):
        reserva.id = self.contador_reserva_id
        self.reservas.append(reserva)
        self.contador_reserva_id += 1
        return reserva

    def obtener_todas_las_reservas(self):
        return self.reservas
        
    def actualizar_estado_mesa(self, id_mesa, nuevo_estado):
        mesa = self.obtener_mesa_por_id(id_mesa)
        if mesa:
            mesa.estado = nuevo_estado