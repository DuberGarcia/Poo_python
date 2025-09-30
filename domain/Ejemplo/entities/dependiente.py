from entities.asociado import Asociado


class Dependiente(Asociado):

    def asignar_servicio(self, servicio):
        self.servicios.append(servicio)