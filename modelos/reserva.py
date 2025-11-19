class Reserva:
    def __init__(self, id_reserva, id_mesa, cliente, fecha, hora):
        self.id = id_reserva
        self.id_mesa = id_mesa
        self.cliente = cliente
        self.fecha = fecha
        self.hora = hora