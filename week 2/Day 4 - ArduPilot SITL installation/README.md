**ArduPilot SITL installation**  
  
# Understand the three testing environments  
  
## Software in the Loop (SITL)  
  
<img src="image.png" width="350">  
  
The flight controller firmware runs as software on your computer. A simulated environment provides sensor data and models aircraft behaviour.  
• No physical flight controller required.  
• No physical motors or ESCs required.  
• Useful for testing flight control software safely.  
  
## Haardware in the Loop (HITL)  
  
<img src="image-1.png" width="350">  
  
A physical flight controller executes the firmware, while a simulator provides simulated sensor inputs and receives actuator outputs.  
• Requires physical flight controller hardware.  
• Tests actual hardware and firmware interaction.  
• More realistic hardware i ntegration testing.  

## Real Flight Testing  
  
<img src="image-2.png" width="350">  
  
The actual aircraft flies using its physical flight conroller, sensors, motors, ESCs and battery.  
• Real aerodynamic forces
• Real sensor measurements 
• Actual propulsion and flight dynamics  

### Comparison  
  
|Parameter|SITL|HITL|Real Flight|    
|-|-|-|-|    
|Flight controller|Software|Physical|Physical|  
|Sensors|Simulated|Simulated|Physical|  
|Motors|Simulated|Simulated loads|Physical|  
|Aircraft|Simulated|Simulated|Physical|  
|Hardware testing|No|Yes|Yes|  

#ArduPilot Architecture  
  
1. Mission Planner (Windows) : Ground Control Station - monitoring and commands  
2. MAVLink communication : Telemetry and command protocol  
3. MAVProxy (Ubuntu/WSL2): Communication router and console  
4. ArduCopter SITL firmware: Flight modes, estimation, control and simulated vehicle logic  
5. SITL simulation environment: Simulated GPS, IMU, barometer, vehicle physics and position  

**One important distinction:**  
• ArduPilot is the autopilot software.  
• ArduCopter is its multirotor firmware.
• SITL allows that firmware to run without a physical flight controller.  
• MAVProxy routes MAVLink messages.  
• Mission Planner provides the graphical interface for interacting with the vehicle.  

#### Flight modes supported by ArduPilot  
  
|Firmware|vehicle|  
|-|-|  
|ArduCoptor|Multirotor|  
|ArduPlane|Fixed wing|  
|ArduRover|Ground vehicle|  
|ArduSub|Underwater vehicle|  
|ArduHeli|Helicopter|  
   
# Practical Work  
  
1. Open Ubuntu 24.04 from windows start  
2. In the terminal prompt check if (venv-ardupilot) is visible. *venv-virtual environment*  
3. If (venv-ardupilot) isn't visible, execute **source ~/venv-ardupilot/bin/activate**  
4. Navigate to autopilot, **cd ~/ardupilot**  
*cd-change directory, ~ - ubuntu home directory*  
5. Navigate to arducoptor, **cd ~/ardupilot/ArduCopter**  
6. Execute the launch command, **../Tools/autotest/sim_vehicle.py --console --map**  
• sim_vehicle.py - Starts the ArduPilot SITL simulation  
• --console - Opens the MAVProxy telemetry console  
• --map - Opens the simulated vehicle map  
7. Open mission planner  
8. Verify HUD and telemetry  