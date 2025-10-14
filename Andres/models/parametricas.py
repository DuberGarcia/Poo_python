from enum import Enum

class TiposServicios(Enum):
    AHORROS_VISTA = "AHORROS A LA VISTA"
    AHORRO_COOPROKIDS = "AHORRO COOPROKIDS"
    AHORROS_VIVIENDA = "AHORROS VIVIENDA"
    APORTES = "APORTES"
    CREDITO_CARTERA_GENERAL = "CREDITO CARTERA GENERAL"
    CREDITO_CUPO_ROTATIVO = "CREDITO CUPO ROTATIVO"
    SOLIDARIDAD = "SOLIDARIDAD"

class TipoFormulario(Enum):
    DEPENDIENTE = "DEPENDIENTE"
    INDEPENDIENTE = "INDEPENDIENTE"
    COOPROKIDS = "COOPROKIDS"

class TipoFormasPago(Enum):
    EFECTIVO = "EFECTIVO"
    CHEQUE = "CHEQUE"
    TRASLADO_CUENTA = "TRASLADO DE CUENTA"
    TRANSFERENCIA = "TRANSFERENCIA ELECTRONICA"
    PAGOS_NOMINA = "PAGOS NOMINA"
    NUEVO_CDAT = "NUEVO CDAT"
    DESEMBOLSO_CREDITO = "DESEMBOLSO DE CRÉDITO"
    PAGO_CREDITOS = "PAGO DE CREDITOS"
    CUENTA_POR_PAGAR = "CUENTA POR PAGAR"
    NEGOCIACION_BANCARIA = "NEGOCIACION BANCARIA"
    CASTIGO_CARTERA = "CASTIGO DE CARTERA"
    EFECTY_CREDITOS = "Efecty Créditos"
    PAGOS_TERCEROS = "PAGOS A OTROS TERCEROS"
    REVERSIONES_CXP = "REVERSIONES CXP"
    PSE_CREDITOS = "PSE Créditos"
    PAGO_AFIANZAFONDOS = "PAGO AFIANZAFONDOS"
    PSE_AHORROS = "PSE Ahorros"
    PSE_APORTES = "PSE Aportes"
    EFECTY_AHORROS = "Efecty Ahorros"
    EFECTY_APORTES = "Efecty Aportes"
    PSE_SOLIDARIDAD = "PSE Solidaridad"


class TipoTransaccion(Enum):
    CONSIGNACION = "CONSIGNACION"
    RETIRO = "RETIRO"

FORMAS_PAGO_POR_SERVICIO: dict[TiposServicios, list[TipoFormasPago]] = {
    TiposServicios.AHORROS_VISTA: [
        TipoFormasPago.EFECTIVO,
        TipoFormasPago.TRASLADO_CUENTA,
        TipoFormasPago.TRANSFERENCIA,
        TipoFormasPago.PSE_AHORROS,
        TipoFormasPago.EFECTY_AHORROS
    ],
    TiposServicios.AHORRO_COOPROKIDS: [
        TipoFormasPago.EFECTIVO,
        TipoFormasPago.TRASLADO_CUENTA,
        TipoFormasPago.PSE_AHORROS
    ],
    TiposServicios.AHORROS_VIVIENDA: [
        TipoFormasPago.TRANSFERENCIA,
        TipoFormasPago.TRASLADO_CUENTA,
        TipoFormasPago.PSE_AHORROS
    ],
    TiposServicios.APORTES: [
        TipoFormasPago.EFECTIVO,
        TipoFormasPago.TRANSFERENCIA,
        TipoFormasPago.PSE_APORTES,
        TipoFormasPago.EFECTY_APORTES
    ],
    TiposServicios.CREDITO_CARTERA_GENERAL: [
        TipoFormasPago.DESEMBOLSO_CREDITO,
        TipoFormasPago.PAGO_CREDITOS,
        TipoFormasPago.EFECTY_CREDITOS,
        TipoFormasPago.PSE_CREDITOS,
        TipoFormasPago.CHEQUE,
        TipoFormasPago.TRANSFERENCIA
    ],
    TiposServicios.CREDITO_CUPO_ROTATIVO: [
        TipoFormasPago.DESEMBOLSO_CREDITO,
        TipoFormasPago.PAGO_CREDITOS,
        TipoFormasPago.TRANSFERENCIA,
        TipoFormasPago.CHEQUE
    ],
    TiposServicios.SOLIDARIDAD: [
        TipoFormasPago.EFECTIVO,
        TipoFormasPago.PSE_SOLIDARIDAD,
        TipoFormasPago.TRANSFERENCIA
    ]
}

class ProcesoSistema(Enum):
    CAJA = "CAJA"

FORMAS_PAGO_POR_PROCESO: dict[ProcesoSistema, list[TipoFormasPago]] = {
    ProcesoSistema.CAJA: [
        TipoFormasPago.EFECTIVO,
        TipoFormasPago.CHEQUE
    ]
}