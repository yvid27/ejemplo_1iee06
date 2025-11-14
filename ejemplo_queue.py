
from queue import Queue
from threading import Thread, Lock

# Cola de tareas
cola_consultas = Queue()
cola_escrituras = Queue()
lock = Lock()

# Hilo que procesa consultas
def procesar_consultas():
    while True:
        codigo = cola_consultas.get()  # toma la siguiente solicitud
        fila_notas = busca_fila(codigo)  # función que lee el CSV
        print(f"[Hilo-BUSCAR] {codigo} -> {fila_notas}")
        cola_consultas.task_done()

# Hilo que procesa escrituras
def procesar_escrituras():
    while True:
        tarea = cola_escrituras.get()
        with lock:
            # modificar el CSV
            registrar_o_corregir(tarea)
        print(f"[Hilo-ESCRIBIR] {tarea}")
        cola_escrituras.task_done()

# Arrancar hilos
Thread(target=procesar_consultas, daemon=True).start()
Thread(target=procesar_escrituras, daemon=True).start()
