from entities.asociado import Asociado


class Especial(Asociado):

    def __init__(self, nombre, edad, compania):
        super().__init__(nombre, edad, compania)
        self.asociado = None

    def asignar_servicio(self, servicio):
        self.servicios.append(servicio)