import datetime
from models.asociados import AsociadoDependienteFactory
from models.servicios import Servicio 
from models.parametricas import TiposServicios, TipoFormulario, TipoTransaccion, TipoFormasPago
from models.servicios_asociados import Cuenta
from models.cajas import MovimientoCaja, MovimientoCajaFormaPago, Caja


servicioAportes = Servicio("001", TiposServicios.APORTES, [TipoFormulario.DEPENDIENTE, TipoFormulario.INDEPENDIENTE, TipoFormulario.COOPROKIDS], True, False, 71000)
servicioAhorrosVista = Servicio("003", TiposServicios.AHORROS_VISTA, [TipoFormulario.DEPENDIENTE, TipoFormulario.INDEPENDIENTE], True, True, 0)

factory = AsociadoDependienteFactory()
asociadoDependiente = factory.crear_asociado("12345", "Andrés Sánchez", "1990-01-01")
cuentaAportes = Cuenta(servicioAportes, asociadoDependiente)
cuentaAhorros = Cuenta(servicioAhorrosVista, asociadoDependiente)



cajaBarranca = Caja("Barranca")
cajaBarranca.abrir_caja(100000000)

fecha_hoy = datetime.datetime.now().date()
registro_diario = cajaBarranca.transacciones_por_dia.get(fecha_hoy)

print(registro_diario)

abonos = [
            MovimientoCajaFormaPago(TipoFormasPago.EFECTIVO, 50000),
            MovimientoCajaFormaPago(TipoFormasPago.CHEQUE, 5000)
        ]
transaccionCaja = MovimientoCaja(cajaBarranca, cuentaAhorros, TipoTransaccion.CONSIGNACION, abonos)

abonos = [MovimientoCajaFormaPago(TipoFormasPago.EFECTIVO, 1)]
transaccionCaja = MovimientoCaja(cajaBarranca, cuentaAhorros, TipoTransaccion.RETIRO, abonos)

fecha_hoy = datetime.datetime.now().date()
registro_diario = cajaBarranca.transacciones_por_dia.get(fecha_hoy)

print(registro_diario)
print(registro_diario.ver_movimientos())

print(cuentaAhorros.ver_extracto())
