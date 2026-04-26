# Spot Robot ROS2 Simulation

Simulation du robot Spot de Boston Dynamics avec ROS2 Jazzy et RViz2.

## Prérequis
- Ubuntu 24.04
- ROS2 Jazzy
- champ package

## Lancer le projet

### 1. Activer l'environnement
```bash
source /opt/ros/jazzy/setup.bash
source ~/spot_ws/install/setup.bash
```

### 2. Lancer RViz2
```bash
ros2 launch champ_config bringup.launch.py rviz:=true
```

### 3. Lancer la marche
```bash
python3 spot_walk.py
```

### 4. Arrêter le robot
```bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
```
