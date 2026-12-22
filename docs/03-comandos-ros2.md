# Comandos de ROS 2

Solo para la versión ROS. Requiere la imagen Ubuntu del robot, su firmware para el ESP32 y la máquina virtual del fabricante. Robot y máquina virtual deben estar en la misma red.

## Dominio de comunicación

Ejecute en **ambos equipos**, en cada terminal nueva. Use el mismo número en su par robot y PC, y uno distinto al de otros grupos.

```bash
export ROS_DOMAIN_ID=1
```

## Prueba de comunicación

```bash
tiki@tiki-mini:~$ ros2 run demo_nodes_py talker
```

```bash
ros2@ros2-vm:~$ ros2 run demo_nodes_py listener
```

Ver los nodos activos.

```bash
ros2@ros2-vm:~$ rqt_graph
```

## Compilar el paquete base

Necesario si reinstala la imagen original. Antes aplique el parche `.py` de K-Lab, que corrige la lectura de encoders y el envío de comandos a los motores.

```bash
tiki@tiki-mini:~$ cd ~/ros2_ws
tiki@tiki-mini:~/ros2_ws$ colcon build --packages-select tiki_base
tiki@tiki-mini:~/ros2_ws$ source install/setup.bash
```

## Iniciar el robot

`tmux` mantiene el proceso activo aunque se cierre la conexión.

```bash
tiki@tiki-mini:~$ tmux new -s ros
tiki@tiki-mini:~$ ros2 launch tiki_bringup tiki.launch.py
```

Si el lanzamiento falla, ejecútelo de nuevo. Para salir sin detenerlo pulse `Ctrl + B` y luego `D`. Para volver use `tmux attach -t ros`.

## Visualizar en RViz2

```bash
ros2@ros2-vm:~$ rviz2
```

| Elemento | Configuración |
|---|---|
| Fixed Frame | `odom` |
| TF | Agregar |
| RobotModel | Description Topic en `/robot_description` |
| LaserScan | Topic en `/scan` |

## Crear un mapa (SLAM)

Mantenga el robot iniciado. Use una terminal de la máquina virtual por cada comando.

```bash
ros2@ros2-vm:~$ ros2 launch tiki_slam slam.launch.py
ros2@ros2-vm:~$ rviz2 -d ~/.rviz2/nav2_default_view.rviz
ros2@ros2-vm:~$ ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Cuando termine de recorrer el área, guarde el mapa.

```bash
ros2@ros2-vm:~$ ros2 run nav2_map_server map_saver_cli -f /home/ros2/map01
```

## Navegar con el mapa

Detenga SLAM y ejecute.

```bash
ros2@ros2-vm:~$ ros2 launch tiki_navigation bringup.launch.py map:=/home/ros2/map01.yaml
ros2@ros2-vm:~$ rviz2 -d ~/.rviz2/nav2_default_view.rviz
```
