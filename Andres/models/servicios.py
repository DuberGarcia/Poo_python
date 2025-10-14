from models.parametricas import TipoFormulario, TiposServicios

class Servicio:
    def __init__(self, codigo_servicio: str, tipo_servicio: TiposServicios, tipo_formulario: TipoFormulario, permite_deposito: bool = True, permite_retiro: bool = True, valor_pago_fijo : int = 0):
        self.codigo_servicio = codigo_servicio
        self.tipo_servicio = tipo_servicio
        self.tipo_formulario = tipo_formulario
        self.permite_retiro = permite_retiro
        self.permite_deposito = permite_deposito
        self.valor_pago_mes = valor_pago_fijo

    def __str__(self):
        return f"Servicio(codigo_servicio={self.codigo_servicio}, tipo_servicio={self.tipo_servicio}, tipo_formulario={self.tipo_formulario}, valor_pago_mensual={self.valor_pago_mes})"

# servicioAhorrosVista = Servicio("001", TiposServicios.AHORROS_VISTA, [TipoFormulario.DEPENDIENTE, TipoFormulario.INDEPENDIENTE], True, True)
# servicioAhorroCooprokids = Servicio("002", TiposServicios.AHORRO_COOPROKIDS, [TipoFormulario.COOPROKIDS], True, True)
# servicioAhorrosVivienda = Servicio("003", TiposServicios.AHORROS_VIVIENDA, [TipoFormulario.DEPENDIENTE, TipoFormulario.INDEPENDIENTE], True, True)
# servicioAportes = Servicio("004", TiposServicios.APORTES, [TipoFormulario.DEPENDIENTE, TipoFormulario.INDEPENDIENTE], True, False)
# servicioSolidaridad = Servicio("007", TiposServicios.SOLIDARIDAD, [TipoFormulario.COOPROKIDS, TipoFormulario.DEPENDIENTE, TipoFormulario.INDEPENDIENTE], True, False)

