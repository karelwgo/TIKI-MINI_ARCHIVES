# Comandos de Linux

## Primer acceso por cable

1. Encienda el robot con los motores apagados.
2. Conecte al PC el puerto USB-C de la consola de la Raspberry Pi. El otro puerto USB-C pertenece al ESP32.
3. En Windows, pulse `Win + R`, ejecute `devmgmt.msc` y anote el puerto COM en "Puertos (COM y LPT)".
4. En PuTTY elija `Serial`, escriba el puerto COM y use 115200 baudios.
5. Pulse `Enter` e inicie sesión con el usuario `tiki`. La contraseña no se muestra al escribirla.

Si Windows no reconoce el puerto, instale el [controlador VCP de FTDI](https://ftdichip.com/drivers/vcp-drivers/).

## Red Wi-Fi

Buscar y listar redes (salga de la lista con `q`).

```bash
sudo nmcli dev wifi rescan
sudo nmcli dev wifi list
```

Conectar a la red del laboratorio. El comando pedirá la contraseña.

```bash
sudo nmcli dev wifi connect "KLAN" --ask
```

Ver la dirección IP, en el campo `inet` de `wlan0`.

```bash
ifconfig
```

### IP fija (opcional)

Las direcciones son un ejemplo. Use una libre dentro de la subred de KLAN.

```bash
sudo nmcli connection modify "KLAN" \
  ipv4.addresses "192.168.0.150/24" \
  ipv4.gateway "192.168.0.1" \
  ipv4.method manual
sudo nmcli connection up "KLAN"
```

## Acceso remoto

Jupyter Lab se inicia solo al encender el robot. Con el PC en la misma red, abra `http://IP_DEL_ROBOT:8888` en el navegador.

Para entrar por SSH desde el PC.

```bash
ssh tiki@IP_DEL_ROBOT
```

Copiar una carpeta desde Windows (CMD) al robot.

```bash
scp -r C:\ruta\carpeta tiki@IP_DEL_ROBOT:~/
```

## Cámara y puerto serial

Abrir el archivo de configuración.

```bash
sudo nano /boot/firmware/config.txt
```

Agregar al final, o completar la sección `[all]` existente.

```ini
[all]
enable_uart=1
dtoverlay=ov5647
dtoverlay=uart3
```

Guarde con `Ctrl + X`, `Y` y `Enter`. Después reinicie.

```bash
sudo reboot
```

`ov5647` es el modelo de cámara. Verifique que coincida con la cámara instalada. `uart3` habilita `/dev/ttyAMA3`, el enlace con el ESP32.

## Archivos y carpetas

| Comando | Función |
|---|---|
| `cd carpeta` | Entrar a una carpeta |
| `cd ~` | Volver a la carpeta personal |
| `ls` | Listar el contenido |
| `rm -rf carpeta` | Borrar una carpeta sin confirmación. Revise la ruta antes |

## Solución de problemas

| Síntoma | Qué revisar |
|---|---|
| Los motores no responden | Interruptor de motores, modo PWM o PID y batería |
| El motor se detiene al cambiar de modo | Es normal. Envíe la consigna de nuevo |
| Lecturas seriales erróneas | Solo un programa debe usar `/dev/ttyAMA3` |
| No abre Jupyter Lab | Misma red, IP correcta y puerto 8888 |
