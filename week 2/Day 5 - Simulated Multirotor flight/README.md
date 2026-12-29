**Simulated Multirotor Flight**  
  
# GCS Interface  
  
A Ground Control Station is software that allows an operator to communicate with an autopilot, monitor aircraft conditions and issue commands.  

• ArduPilot: ArduPilot software  
• SITL: Simulates the flight controller and aircraft without physical hardware  
• Mission Planner: Ground Control Station  
• MAVLink: Communication protocol between the autopilot and GCS  
  
<img src="image.png" width="350">  

**Important areas of Mission Planner**  
  
|Interface element|Function|  
|-|-|  
|HUD|Display artificial horizon, heading, attitude and airspeed|  
|Map|Displays aircraft location and mission waypoints|  
|Flight mode|Shows the current autopilot mode|  
|GPS status|Displays GPS fix and setellite information|  
|Battery monitor|Displays simulated battery voltage|  
|Messages|Displays autopilot status and warnings|  
|Arm/Disarm|Controls whether motors are enabled|  
  
# HUD  
  
<img src="image-1.png" width="350">  
  
The Heads-Up Display (HUD) provides a real time representation of the aircraft's flight condition.  
Parameters:  
1. Roll: Rotation around the longitudinal axis. Controls banking left and right.  
2. Pitch: Rotation around the lateral axis. Controls nose-up and nose-down movement.  
3. Yaw: Rotation around the vertical axis. Controls heading.  
4. Altitude: Height above the reference level.  
5. Heading: Direction in which the aircraft points.  
6. Ground speed: Speed relative to the ground.  
7. Vertical speed: Rate of climbing or descending.  

# Practical Work  
  
A waypoint is a predefined geographical location that the aircraft is instructed to reach.  

1. Navigate to ArduPilot directry: **cd ~/ardupilot/ArduCopter**  
2. Launch SITL: **../Tools/autotest/sim_vehicle.py --console --map**  
3. Open missiom planner  

|Waypoint|Purpose|Altitude|  
|-|-|-|  
|WP1|Takeoff|10m|  
|WP2|Move forward|10m|  
|WP3|Turn towards another location|10m|  
|WP4|Return towards starting location|10m|  
|WP5|Land|0m|  