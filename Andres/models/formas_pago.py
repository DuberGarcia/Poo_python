from enum import Enum
from abc import ABC, abstractmethod 
from models.servicios import Cuenta
from models.parametricas import FormasPago, TipoTransaccion


class FormaPago(ABC):
    def __init__(self, formapago: FormasPago):
        self.formapago = formapago
        self.valor = 0.0
        self.descripcion = ""
    
    @abstractmethod
    def aplicar(self, valor: float):
        pass

class FormaPagoEfectivo(FormaPago):
    def __init__(self):
        super().__init__(FormasPago.EFECTIVO)
        self.descripcion = "Pago realizado en efectivo"

    def aplicar(self, valor: float):
        self.valor = valor
        print(f"Aplicando pago en efectivo por valor de {self.valor}.")

class FormaPagoCheque(FormaPago):
    def __init__(self, numero_cheque: str = "", banco: str = ""):
        super().__init__(FormasPago.CHEQUE)
        self.numero_cheque = numero_cheque
        self.banco = banco
        self.descripcion = f"Pago realizado con cheque número {self.numero_cheque} del banco {self.banco}"

    def aplicar(self, valor: float):
        self.valor = valor
        print(f"Aplicando pago con cheque por valor de {self.valor} del banco {self.banco} con número {self.numero_cheque}.")

class FormaPagoTransferencia(FormaPago):
    def __init__(self, cuenta_destino: str = ""):
        super().__init__(FormasPago.TRANSFERENCIA)
        self.cuenta_destino = cuenta_destino
        self.descripcion = f"Pago realizado por transferencia a {self.cuenta_destino}"

    def aplicar(self, valor: float):
        self.valor = valor
        print(f"Aplicando pago por transferencia por valor de {self.valor}. A la cuenta destino {self.cuenta_destino}.")   

class FormaPagoTrasladoCuenta(FormaPago):
    def __init__(self, cuenta: Cuenta, tipo_transaccion: TipoTransaccion):
        super().__init__(FormasPago.TRASLADO_CUENTA)
        self.cuenta_destino = cuenta.numero_cuenta
        self.tipo_transaccion = tipo_transaccion
        self.descripcion = f"Traslado de cuenta a {self.cuenta_destino}"

    def aplicar(self, valor: float):
        if self.tipo_transaccion == TipoTransaccion.CONSIGNACION:
            self.cuenta.consignar(valor)
            print(f"Aplicando traslado por consignación a la cuenta {self.cuenta_destino} por valor de {valor}. Nuevo saldo: {self.cuenta.saldo}")

        elif self.tipo_transaccion == TipoTransaccion.RETIRO:        
            print(f"Saldo antes del retiro: {self.cuenta.saldo}")
            self.cuenta.retirar(valor)
            print(f"Aplicando traslado por retiro de la cuenta {self.cuenta_destino} por valor de {valor}. Nuevo saldo: {self.cuenta.saldo}")

class FormaPagoFactory(ABC):

    @abstractmethod
    def crear_forma_pago(self) -> FormaPago:
        pass

class EfectivoFactory(FormaPagoFactory):
    def crear_forma_pago(self) -> FormaPago:
        return FormaPagoEfectivo()
    
class ChequeFactory(FormaPagoFactory): 
    def __init__(self, numero_cheque: str, banco: str):
        self.numero_cheque = numero_cheque
        self.banco = banco

    def crear_forma_pago(self) -> FormaPago:
        return FormaPagoCheque(self.numero_cheque, self.banco)
    
class TransferenciaFactory(FormaPagoFactory):
    def __init__(self, cuenta_destino: str = ""):
        self.cuenta_destino = cuenta_destino

    def crear_forma_pago(self) -> FormaPago:
        return FormaPagoTransferencia(self.cuenta_destino)
    
class TrasladoCuentaFactory(FormaPagoFactory):
    def __init__(self, cuenta: Cuenta, tipo_transaccion: TipoTransaccion):
        self.cuenta = cuenta
        self.tipo_transaccion = tipo_transaccion

    def crear_forma_pago(self) -> FormaPago:
        return FormaPagoTrasladoCuenta(self.cuenta, self.tipo_transaccion)




# factory = EfectivoFactory()
# forma_pago_efectivo = factory.crear_forma_pago()
# forma_pago_efectivo.aplicar(100.0)

# factory_cheque = ChequeFactory("123456", "Banco Davivienda")
# forma_pago_cheque = factory_cheque.crear_forma_pago()
# forma_pago_cheque.aplicar(200.0)

# factory_transferencia = TransferenciaFactory("Cuenta Destino 001")
# forma_pago_transferencia = factory_transferencia.crear_forma_pago()
# forma_pago_transferencia.aplicar(300.0)



# asociadoDependiente = Asociado("12345", "Andrés Sánchez", TipoFormulario.DEPENDIENTE, "1990-01-01")
# servicio_ahorros = Servicio("S001", "AHORROS_VISTA", "DEPENDIENTE")
# cuenta = Cuenta(servicio_ahorros, asociadoDependiente)
# factory_traslado = TrasladoCuentaFactory(cuenta, TipoTransaccion.CONSIGNACION)
# forma_pago_traslado = factory_traslado.crear_forma_pago()
# forma_pago_traslado.aplicar(400.0)

# print(cuenta)