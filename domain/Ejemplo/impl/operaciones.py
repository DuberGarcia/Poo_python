from interfaces.interface import Operaciones
from entities.dependiente import Dependiente
from entities.especial import Especial


class Afiliaciones(Operaciones):

    def afiliar_asociado(self, compania, servicios, datos_laborales, nombre, edad):
        if compania.activo:
            if edad < 18:
                asociado = Especial(nombre, edad, compania)
            else:
                asociado = Dependiente(nombre, edad, compania)

            for servicio in servicios:
                asociado.asignar_servicio(servicio)

            for datos in datos_laborales:
                asociado.datos_laborales.append(datos)

            return asociado
        else:
            raise ValueError("La compañía no está activa para afiliar asociados.")