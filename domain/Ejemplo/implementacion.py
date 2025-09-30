from impl.operaciones import Afiliaciones
from entities.compania import Compania
from entities.servicios import Servicio
from entities.datos_laborales import DatosLaborales


def demonstrar_operaciones():

    operaciones = Afiliaciones()

    # Datos de ejemplo
    compania = Compania("Cooprodecol", "890.902.922-6",activo=True)
    servicios = [Servicio("Ahorro a la vista"), Servicio("Aportes")]

    # Datos Asociado
    datos_laborales = [DatosLaborales("SyH", "Activo", 2000000)]
    nombre = "Juan Perez"
    edad = 25

    try:
        asociado = operaciones.afiliar_asociado(compania, servicios, datos_laborales, nombre, edad)
        print(f"Asociado {asociado.nombre} afiliado exitosamente con {len(asociado.servicios)} servicios.")
    except ValueError as e:
        print(e)