class Mesa:
    def __init__(self, id_mesa, capacidad, estado="Libre"):
        self.id = id_mesa
        self.capacidad = capacidad
        self.estado = estado

    def __str__(self):
        return f"Mesa {self.id} (Cap: {self.capacidad}) - {self.estado}"