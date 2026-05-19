import platform
import socket
import os
import psutil


ip = socket.gethostbyname(socket.gethostname())


print("===Olá, Ygor! Bem vindo ao Raspberry Pi.===\n")

print("===Informações do Sistema===\n")
print(f"Sistema Operacional: {platform.system()}")
print(f"Versão do Sistema: {platform.release()}")
print(f"Arquitetura: {platform.machine()}")
print(f"Hostname: {socket.gethostname()}")
print(f"Usuário Atual: {os.getenv('USER')}")
print(f"IP: {ip}")

print("\n===CPU===\n")
print(f"Uso da CPU: {psutil.cpu_percent(interval=1)}%")

print("\n===Memória RAM===\n")
mem = psutil.virtual_memory()
memcalc = (1024**3)

print(f"Total: {mem.total/memcalc:.2f} GB")
print(f"Usada: {mem.used/memcalc:.2f} GB")
print(f"Livre: {mem.available/memcalc:.2f} GB")
print(f"Uso: {mem.percent}%")


print("\n===Temperatura do Dispositivo===\n")

try:
	with open("/sys/class/thermal/thermal_zone0/temp", "r") as temp_file:
		temp = int(temp_file.read())/1000
		print(f"Temperatura da CPU: {temp:1f}ºC")
except:
	print("Não foi possível aferir a temperatura")

