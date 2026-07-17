import sys
import socket
import threading
import queue

def obtener_argumentos():
    if len(sys.argv) != 4:
        print("Uso: python3 scanner.py <ip> <puerto_inicial> <puerto_final>")
        sys.exit() 
    return sys.argv[1], int(sys.argv[2]), int(sys.argv[3])

def escanear(ip, puerto,lock,resultados):
    s = socket.socket()
    s.settimeout(0.5)
    try:
        s.connect((ip, puerto))
        try:
            servicio = socket.getservbyport(puerto)
        except OSError:
            servicio = "desconocido"
        lock.acquire()
        resultados.append((puerto, f"Puerto {puerto} - {servicio}"))
        lock.release()
    except (ConnectionRefusedError, TimeoutError):
        pass

def worker(ip,cola,lock,resultados):
    while not cola.empty():
        puerto = cola.get()
        escanear(ip, puerto,lock,resultados)

#Main Code
resultados = []
ip, puerto_inicio, puerto_fin = obtener_argumentos()
cola = queue.Queue()
lock = threading.Lock()
hilos = []

for i in range(puerto_inicio,puerto_fin+1):
    cola.put(i)

for i in range (1,101):
    hilo = threading.Thread(target=worker, args=(ip, cola, lock, resultados))
    hilo.start()
    hilos.append(hilo) #Guardamos el hilo

for hilo in hilos:
    hilo.join()

for resultado in sorted(resultados):
    print(f"{resultado[1]}")
