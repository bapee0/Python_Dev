import sys
import requests
import threading
import queue
from colorama import Fore, Style, init
init()

def banner():
    print(Fore.CYAN + """
          ╔══════════════════════════════╗
          ║         BRUTER v1.0          ║
          ║   Directory Brute Forcer     ║
          ║         By: Bapee            ║
          ╚══════════════════════════════╝""" + Style.RESET_ALL)
def obtener_argumentos():
    if len(sys.argv) != 3:
        print("Uso: python3 bruter.py <url> <wordlist>")
        sys.exit()

    return sys.argv[1], sys.argv[2]

def brute_force(url,linea,resultados):
    print(Fore.YELLOW + f"Probando {url}/{linea}" + Style.RESET_ALL)
    respuesta = requests.get(f"{url}/{linea}")
    if respuesta.status_code != 404:
        print(Fore.GREEN + f"{url}/{linea} = {respuesta.status_code}" + Style.RESET_ALL)
        resultados.append(f"{url}/{linea} = {respuesta.status_code}")

def worker(url,cola,resultados):
    while not cola.empty():
        linea = cola.get()
        brute_force(url,linea,resultados)

#Main code
banner()
url,wordlist = obtener_argumentos()
cola = queue.Queue()
hilos = []
resultados = []

with open(wordlist) as f:
    for linea in f:
        linea = linea.strip()
        cola.put(linea)

for  i in range(1,51):
    hilo = threading.Thread(target=worker, args=(url,cola,resultados))
    hilo.start()
    hilos.append(hilo) #Guardamos el hilo

for hilo in hilos:
    hilo.join()

with open("resultados_brute.txt","w") as f:
    for resultado in resultados:
        f.write(resultado + "\n")
