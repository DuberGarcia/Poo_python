from abc import ABC, abstractmethod
from typing import List

from entities.datos_laborales import DatosLaborales


class Asociado(ABC):

    def __init__(self, nombre, edad, compania):
        self.nombre = nombre
        self.edad = edad
        self.compania = compania
        self.servicios = []
        self.datos_laborales: List[DatosLaborales] = []

    @abstractmethod
    def asignar_servicio(self, servicio):
        pass