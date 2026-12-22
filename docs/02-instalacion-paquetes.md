# Instalación de paquetes

Los comandos se ejecutan en el robot, en la versión OpenCV. Puede usar la consola serial, SSH o una terminal de Jupyter Lab (`File > New > Terminal`).

## Con internet

| Paquete | Uso | Comando |
|---|---|---|
| `simple-pid` | Control PID en Python | `pip install simple-pid` |
| `ipywidgets` | Controles y video en notebooks | `pip install ipywidgets` |
| `rplidar-roboticia` | Sensor LiDAR | `pip install rplidar-roboticia` |
| `ultralytics` | Detección de objetos con YOLO | `pip install ultralytics` |

El material del curso usa `ultralytics` pero no incluye su comando de instalación. El indicado es el estándar y falta probarlo en el robot.

Después de instalar, recargue Jupyter Lab con `F5`. Si un notebook no encuentra el paquete, reinicie su kernel.

Verificar la instalación.

```bash
pip show simple-pid ipywidgets rplidar-roboticia ultralytics
```

## Sin internet

Ejemplo con `rplidar-roboticia`. Requiere un PC con Windows, Python, pip e internet.

`pip download` elige archivos para el equipo donde se ejecuta. Este método sirve para paquetes de Python puro como `rplidar-roboticia`. No lo use sin cambios para `ultralytics`.

### 1. Descargar en el PC (CMD)

```bat
cd %USERPROFILE%\Downloads
mkdir rplidar_offline
cd rplidar_offline
pip download rplidar-roboticia
```

### 2. Conectar el PC a la red del robot y transferir

```bat
scp -r %USERPROFILE%\Downloads\rplidar_offline tiki@IP_DEL_ROBOT:~/
```

En la primera conexión escriba `yes` y luego la contraseña.

### 3. Instalar en el robot

```bash
ssh tiki@IP_DEL_ROBOT
cd ~/rplidar_offline
pip install --no-index --find-links=. rplidar-roboticia
```

Si aparece `externally-managed-environment`, agregue `--break-system-packages` al final. Esta opción modifica el Python del sistema.

### 4. Verificar y limpiar

```bash
python3 -c "from rplidar import RPLidar; print('Instalacion exitosa')"
rm -rf ~/rplidar_offline
```

## Uso del LiDAR

El ejemplo del curso abre el sensor en `/dev/ttyUSB0` a 460800 baudios. Si no conecta, revise qué puerto se asignó.

```bash
ls /dev/ttyUSB*
```
