# TIKI-MINI (K-Lab)

Guía rápida y ejemplos en Python para configurar y programar el robot móvil TIKI-MINI, una plataforma de tracción diferencial con Raspberry Pi 4B (alto nivel) y ESP32 (control en tiempo real).

## Contenido

### Guías

1. [Comandos de Linux](docs/01-comandos-linux.md)
2. [Instalación de paquetes](docs/02-instalacion-paquetes.md)
3. [Comandos de ROS 2](docs/03-comandos-ros2.md)

### Notebooks (Jupyter Lab)

| N.º | Notebook | Tema |
|---|---|---|
| 01 | [LEDs](Tiki-Mini_Robotica/01_LEDS_basico.ipynb) | Arquitectura, protocolo AT y LEDs RGB |
| 02 | [Log](Tiki-Mini_Robotica/02_Log_basico.ipynb) | Mensajes en la pantalla OLED |
| 03 | [Buzzer](Tiki-Mini_Robotica/03_Buzzer_basico.ipynb) | Tonos y melodías |
| 04 | [Motores](Tiki-Mini_Robotica/04_Motores_basico.ipynb) | PWM, PID y cinemática diferencial |
| 05 | [Encoders](Tiki-Mini_Robotica/05_Encoders_basico.ipynb) | Velocidad de rueda y odometría |
| 06 | [IMU](Tiki-Mini_Robotica/06_IMU_basico.ipynb) | Orientación, control P y filtrado |
| 07 | [Visión artificial](Tiki-Mini_Robotica/07_Vision_artificial.ipynb) | Seguimiento de color y códigos QR |
| 09 | [Máquina de estados](Tiki-Mini_Robotica/09_Maquina_de_estados.ipynb) | Evasión de obstáculos con LiDAR |

Se recomienda seguirlos en orden: cada uno da por conocidos los conceptos anteriores.

## Especificaciones principales

| Parámetro | Valor |
|---|---|
| Diámetro de rueda | 65.9 mm |
| Distancia entre ruedas | 200 mm |
| Encoders | Incrementales, 1200 pulsos por vuelta |
| Velocidad en modo PID | -100 a 100 RPM |
| Potencia en modo PWM | -255 a 255 |
| IMU | BNO055, 9 ejes |
| LiDAR | SLAMTEC RPLIDAR C1, 2D, 360° |
| Batería | 6700 mAh, 12.6 V a carga completa |

## Primeros pasos

1. Conecte el robot y el PC a la red del laboratorio.
2. Abra `http://<IP_DEL_ROBOT>:8888` en el navegador para entrar a Jupyter Lab.
3. Cargue los notebooks y ejecute las celdas en orden.

El notebook 09 requiere además la librería `rplidar-roboticia`.

## Antes de operar

- Mantenga apagado el interruptor de motores en las primeras pruebas (piloto azul apagado).
- Para probar los motores, levante el robot de modo que las ruedas giren libremente.
- Cargue la batería con el robot apagado y solo con el cargador de 12 V y 1.5 A.
- Si la batería llega a 9 V, apague el robot y cárguelo.
- Ejecute un solo programa a la vez que use el puerto serial del ESP32.

## Equipos

En los comandos, el texto antes de `$` indica dónde se ejecutan. No lo copie.

| Indicador | Equipo |
|---|---|
| `tiki@tiki-mini` | El robot |
| `ros2@ros2-vm` | La máquina virtual (solo versión ROS) |

Las contraseñas no se publican en este repositorio. Solicítelas al laboratorio.
