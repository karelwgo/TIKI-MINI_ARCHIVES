# TIKI-MINI (K-Lab)

Guía rápida para configurar y usar el robot móvil TIKI-MINI desde la terminal de Linux.

## Contenido

1. [Comandos de Linux](docs/01-comandos-linux.md)
2. [Instalación de paquetes](docs/02-instalacion-paquetes.md)
3. [Comandos de ROS 2](docs/03-comandos-ros2.md)

## Antes de operar

- Mantenga apagado el interruptor de motores en las primeras pruebas (piloto azul apagado).
- Para probar los motores, levante el robot de modo que las ruedas giren libremente.
- Cargue la batería con el robot apagado y solo con el cargador de 12 V y 1.5 A.
- Si la batería llega a 9 V, apague el robot y cárguelo.

## Equipos

En los comandos, el texto antes de `$` indica dónde se ejecutan. No lo copie.

| Indicador | Equipo |
|---|---|
| `tiki@tiki-mini` | El robot |
| `ros2@ros2-vm` | La máquina virtual (solo versión ROS) |

Las contraseñas no se publican en este repositorio. Solicítelas al laboratorio.
