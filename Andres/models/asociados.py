from abc import ABC, abstractmethod
from datetime import date, datetime

from models.parametricas import TipoFormulario

class Asociado(ABC):
    def __init__(self, identificacion, nombre, tipo_formulario:TipoFormulario, fechanacimiento):
        self.identificacion = identificacion
        self.nombre = nombre
        self.tipo_formulario = tipo_formulario
        self.fechanacimiento = datetime.strptime(fechanacimiento, "%Y-%m-%d").date()

        self.edad = self.__edad()
        self.__estado = "Activo"

    @abstractmethod
    def crear_asociado(self):
        pass

    def __edad(self):
        return (date.today() - self.fechanacimiento).days // 365

class AsociadoDependiente(Asociado):
    def __init__(self, identificacion, nombre, fechanacimiento, pagaduria):
        super().__init__(identificacion, nombre, TipoFormulario.DEPENDIENTE, fechanacimiento)
        self.pagaduria = pagaduria

    def crear_asociado(self):
        return f"Asociado Dependiente: {self.nombre}, Identificación: {self.identificacion}, Pagaduría: {self.pagaduria}"

class AsociadoIndependiente(Asociado):
    def __init__(self, identificacion, nombre, fechanacimiento):
        super().__init__(identificacion, nombre, TipoFormulario.INDEPENDIENTE, fechanacimiento)

    def crear_asociado(self):
        return f"Asociado Independiente: {self.nombre}, Identificación: {self.identificacion}"

class AsociadoCooprokids(Asociado):
    def __init__(self, identificacion, nombre, fechanacimiento, asociado_responsable: Asociado):
        super().__init__(identificacion, nombre, TipoFormulario.COOPROKIDS, fechanacimiento)

        if self.edad >= 18:
            raise ValueError("El asociado Cooprokids debe ser menor de edad")
        
        if asociado_responsable.tipoasociado == TipoFormulario.COOPROKIDS:
            raise ValueError("El responsable no puede ser otro asociado Cooprokids")

        self.asociado_responsable = asociado_responsable


    def validar(self):
        if self.asociado_responsable.tipoasociado == TipoFormulario.COOPROKIDS:
            raise ValueError("El responsable no puede ser otro asociado Cooprokids")

        if self.edad >= 18:
            raise ValueError("El asociado Cooprokids debe ser menor de edad")
        
        return True
    
    def crear_asociado(self):
        return f"Asociado Cooprokids: {self.nombre}, Identificación: {self.identificacion}, Responsable: {self.asociado_responsable.nombre}"


class AsociadoFactory(ABC):
    @abstractmethod
    def crear_asociado(self) -> Asociado:
        pass

class AsociadoDependienteFactory(AsociadoFactory):
    def __init__(self):
        self.pagaduria = True

    def crear_asociado(self, identificacion, nombre, fechanacimiento) -> Asociado:
        return AsociadoDependiente(identificacion, nombre, fechanacimiento, self.pagaduria)
    
class AsociadoIndependienteFactory(AsociadoFactory):
    def crear_asociado(self, identificacion, nombre, fechanacimiento) -> Asociado:
        return AsociadoIndependiente(identificacion, nombre, fechanacimiento)

class AsociadoCooprokidsFactory(AsociadoFactory):
    def __init__(self, asociado_responsable: Asociado):
        self.asociado_responsable = asociado_responsable

    def crear_asociado(self, identificacion, nombre, fechanacimiento) -> Asociado:
        return AsociadoCooprokids(identificacion, nombre, fechanacimiento, self.asociado_responsable) 



# factory = AsociadoDependienteFactory()
# asociadoDependiente = factory.crear_asociado("12345", "Andrés Sánchez", "1990-01-01")
# print(asociadoDependiente.identificacion)

# factory2 = AsociadoIndependienteFactory()
# asociadoIndependiente = factory2.crear_asociado("67890", "María Gómez", "1985-05-15")
# print(asociadoIndependiente.identificacion)

# factory3 = AsociadoCooprokidsFactory(asociadoDependiente)
# asociadoCooprokids = factory3.crear_asociado("11223", "Luis Sánchez", "2015-09-30")
# print(asociadoCooprokids.identificacion)

# factory4 = AsociadoCooprokidsFactory(asociadoCooprokids)
# asociadoCooprokids2 = factory4.crear_asociado("44556", "Ana Sánchez", "2016-07-20")
# print(asociadoCooprokids2.identificacion)
