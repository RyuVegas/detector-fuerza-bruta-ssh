from collections import Counter
import re
import argparse

parser = argparse.ArgumentParser(description='Detecta IPs con muchos intentos fallidos de SSH')
parser.add_argument('log', help='ruta al archivo de log')
parser.add_argument('-n', '--umbral', type=int, default=5,
                    help='mínimo de intentos para mostrar una IP')
args = parser.parse_args()

minimo = args.umbral


# Expresión regular para detectar intentos fallidos (SSH) y capturar la IP
# Busca líneas con "Failed password" y extrae la IP IPv4
patron_fallo = re.compile(
    r'(?:Failed password).*?\b((?:\d{1,3}\.){3}\d{1,3})\b'
)

# Counter actúa como un diccionario (tabla hash) optimizado para contar
conteo_ips = Counter()

try:
  with open(args.log, 'r', encoding='utf-8', errors='ignore') as archivo:
    for linea in archivo:
      coincidencia = patron_fallo.search(linea)
      if coincidencia:
        ip = coincidencia.group(1)
        conteo_ips[ip] += 1

  # Mostrar resultados ordenados de mayor a menor frecuencia con un minimo de N
  print(f'IPs con intentos fallidos iguales o mayores a: {minimo}')
  for ip, cantidad in conteo_ips.most_common():
    if cantidad < minimo:
        break # Si es menor, no se imprimen mas, ya está ordenado de mayor a menor
    print(f'{ip}: {cantidad} intentos')

except PermissionError:
  print(
      'Error: Necesitas permisos de superusuario (ejecuta con sudo) para leer'
      ' {auth.log}.'
  )
except FileNotFoundError:
  print(f'Error: No se encontró el archivo {args.log}.')