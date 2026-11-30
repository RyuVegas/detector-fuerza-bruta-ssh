# Detector de fuerza bruta SSH

Script en Python que lee un `auth.log` y muestra las IPs con más
intentos fallidos de contraseña por SSH.

## Uso

    python detector.py <ruta_al_log> [-n UMBRAL]

- `log`: ruta al archivo de log.
- `-n`, `--umbral`: muestra las IPs con N o más intentos (por defecto, 5).

Ejemplo:

    python detector.py ejemplo_auth.log -n 1

## Salida

    IPs con 1 o más intentos fallidos:
    198.51.100.24: 1 intentos

## Cómo funciona

Busca líneas con "Failed password", extrae la IP con una expresión
regular y cuenta los intentos por IP con `Counter`.

## Limitaciones

- Solo detecta fallos de contraseña, no de clave pública.
- No tiene en cuenta el tiempo: no distingue 5 intentos en un minuto
  de 5 en un mes.
- `ejemplo_auth.log` es un ejemplo inventado.
