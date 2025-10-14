
import datetime
from models.servicios_asociados import Cuenta, RegistroExtractoCuenta
from models.parametricas import TipoFormasPago, TipoTransaccion, FORMAS_PAGO_POR_PROCESO, ProcesoSistema

class Caja:
    def __init__(self, nombre_caja: str):
        self.nombre_caja = nombre_caja
        self.saldo_disponible = 0.0
        self.fecha_apertura = None
        self.esta_abierta = False

        self.transacciones_por_dia: dict[datetime.date, TransaccionesDiariasCaja] = {}

    def abrir_caja(self, monto_inicial: float):
        if self.esta_abierta:
            raise ValueError(f"La caja '{self.nombre_caja}' ya está abierta.")
        
        self.saldo_disponible = monto_inicial
        self.fecha_apertura = datetime.datetime.now().date()
        self.esta_abierta = True

        fecha_hoy = self.fecha_apertura
        self.transacciones_por_dia[fecha_hoy] = TransaccionesDiariasCaja(self, fecha_hoy, monto_inicial)

        print(f"Caja '{self.nombre_caja}' abierta con ${monto_inicial}.")


class MovimientoCajaFormaPago:
    def __init__(self, tipo_forma_pago:TipoFormasPago, valor_abono:float):
        self.tipo_forma_pago = tipo_forma_pago
        self.valor_abono = valor_abono

class MovimientoCaja:
    def __init__(self, caja: Caja, cuenta: Cuenta, tipo_transaccion: TipoTransaccion, abonos: list[MovimientoCajaFormaPago]):
        self.caja = caja
        self.abonos = abonos

        if not caja.esta_abierta:
            raise ValueError(f"La caja '{caja.nombre_caja}' no está abierta.")

        if self.validar_transaccion(abonos):
            self.tipo_transaccion = tipo_transaccion
            self.cuenta = cuenta
            self.valor_transaccion = self.total_abonos(abonos)
            
            self.realizar_transaccion(tipo_transaccion, cuenta, self.valor_transaccion)

            fecha_hoy = datetime.datetime.now().date()
            if fecha_hoy not in caja.transacciones_por_dia:
                raise ValueError(f"No se ha inicializado el registro diario para la fecha {fecha_hoy}.")
            
            caja.transacciones_por_dia[fecha_hoy].registrar_movimiento(self)

            extracto = RegistroExtractoCuenta(fecha_hoy, tipo_transaccion, self.valor_transaccion)
            cuenta.afecta_extracto(extracto)

        else:
            raise ValueError("Transacción rechazada: forma de pago no permitida.")

    def realizar_transaccion(self, tipo_transaccion, cuenta, valor_transaccion):
        if tipo_transaccion == TipoTransaccion.CONSIGNACION:
            cuenta.depositar(valor_transaccion)

            self.caja.saldo_disponible += valor_transaccion


            print(f"Depósito de {valor_transaccion} en caja. Nuevo saldo: {cuenta.saldo}")

        elif tipo_transaccion == TipoTransaccion.RETIRO:
            if self.caja.saldo_disponible < valor_transaccion:
                raise ValueError("Saldo insuficiente en caja para realizar el retiro.")

            print(f"Saldo antes del retiro: {cuenta.saldo}")
            
            cuenta.retirar(valor_transaccion)
            self.caja.saldo_disponible -= valor_transaccion

            print(f"Retiro de {valor_transaccion} en caja . Nuevo saldo: {cuenta.saldo}")

        

    def validar_transaccion(self, abonos) -> bool:
        return all(self.permitir_forma_pago(abono.tipo_forma_pago) for abono in abonos)

    def permitir_forma_pago(self, tipo_forma_pago:TipoFormasPago) -> bool:
        return tipo_forma_pago in FORMAS_PAGO_POR_PROCESO.get(ProcesoSistema.CAJA, [])

    def total_abonos(self, abonos):
        return sum(abono.valor_abono for abono in abonos)
    

class TransaccionesDiariasCaja:
    def __init__(self, caja: Caja, fecha: datetime.date, saldo_inicial: float):
        self.caja = caja
        self.fecha = fecha
        self.saldo_inicial = saldo_inicial
        self.movimientos: list[MovimientoCaja] = []

    def registrar_movimiento(self, movimiento: MovimientoCaja):
        self.movimientos.append(movimiento)

    def total_ingresos(self):
        return sum(m.valor_transaccion for m in self.movimientos if m.tipo_transaccion == TipoTransaccion.CONSIGNACION)

    def total_egresos(self):
        return sum(m.valor_transaccion for m in self.movimientos if m.tipo_transaccion == TipoTransaccion.RETIRO)

    def saldo_final(self):
        return self.saldo_inicial + self.total_ingresos() - self.total_egresos()

    def validar_consistencia_con_caja(self):
        return self.saldo_final() == self.caja.saldo_disponible
    
    def ver_movimientos(self):
        resultado = []
        for m in self.movimientos:
            resultado.append (f" Movimiento realizado por {m.tipo_transaccion.name} para la cuenta de {m.cuenta.servicio.tipo_servicio.name}: {m.cuenta.numero_cuenta} del asociado {m.cuenta.asociado.nombre} por valor de {m.valor_transaccion}")

        return "\n".join(resultado)
    
    def __str__(self):
        return f"Saldo disponible en caja para retiro {self.caja.saldo_disponible}"