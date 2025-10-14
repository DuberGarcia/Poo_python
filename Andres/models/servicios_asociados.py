from datetime import date
from models.asociados import Asociado
from models.parametricas import TipoFormulario, TiposServicios
from models.servicios import Servicio

SERVICIOS_POR_TIPO_ASOCIADO: dict[TipoFormulario, list[TiposServicios]] = {
    TipoFormulario.COOPROKIDS: [
        TiposServicios.AHORRO_COOPROKIDS,
        TiposServicios.APORTES
    ],
    TipoFormulario.DEPENDIENTE: [
        TiposServicios.AHORROS_VISTA,
        TiposServicios.AHORROS_VIVIENDA,
        TiposServicios.APORTES,
        TiposServicios.SOLIDARIDAD
    ],
    TipoFormulario.INDEPENDIENTE: [
        TiposServicios.AHORROS_VISTA,
        TiposServicios.AHORROS_VIVIENDA,
        TiposServicios.APORTES,
        TiposServicios.SOLIDARIDAD
    ]
}

class Cuenta:
    def __init__(self, servicio: Servicio, asociado: Asociado):

        if not self.permitir_servicio(asociado, servicio.tipo_servicio):
            raise ValueError(f"El asociado de tipo {asociado.tipoasociado} no puede acceder al servicio {servicio.tipo_servicio}")
        
        self.servicio = servicio
        self.asociado = asociado
        self.saldo = 0.0
        self.saldoXExtracto = 0
        self.fecha_apertura = date.today()
        self.numero_cuenta = self.crear_numero_cuenta()

    def permitir_servicio(self, asociado, servicio) -> bool:
        return servicio in SERVICIOS_POR_TIPO_ASOCIADO.get(asociado.tipo_formulario, [])

    def crear_numero_cuenta(self) -> str:
        from random import randint
        return f"{self.servicio.codigo_servicio}-{randint(100000, 999999)}"
    
    def depositar(self, monto: float):
        if self.servicio.permite_deposito is False:
            raise ValueError(f"El servicio {self.servicio.tipo_servicio.value} no permite depósitos.")
        
        self.saldo += monto

    def retirar(self, monto: float):
        if self.servicio.permite_retiro is False:
            raise ValueError(f"El servicio {self.servicio.tipo_servicio.value} no permite retiros.") 
        
        if monto <= 0:
            raise ValueError("El monto a retirar debe ser mayor que cero.")
        
        if monto > self.saldo:
            raise ValueError("Fondos insuficientes para realizar el retiro.")
        self.saldo -= monto

    def __str__(self):
        return f"CuentaServicio(numero_cuenta={self.numero_cuenta}, servicio={self.servicio}, saldo={self.saldo}, fecha_apertura={self.fecha_apertura})"
