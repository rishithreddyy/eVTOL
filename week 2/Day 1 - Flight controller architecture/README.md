**Flight Controller Architecture**  

# Flight controller  

A Flight Controller (FC) is an embedded computing system responsible for controlling an aircraft's flight.  
It continuously:  
1. Receives measurements from onboard sensors  
2. Estimates the aircraft's current state  
3. Compares the current state with the desired state  
4. Calculates the necessary control corrections  
5. Sends commands to the ESCs and other actuators  

*Actuators: A device that converts energy and a control signal into physical motion producing force, torque, or displacement.*  

The flight controller detects this through its gyroscope and accelerometer, processes the measurements, calculates the correction and adjusts the motor outputs to restore the desired attitude.  

## Flight controller hardware vs autopilot software  

### Flight-controller hardware  

<img src="image-1.png" width="350">  
  
This is the physical electronic board containing:  
• Microcontroller/ processor  
• IMU sensors  
• Barometer  
• Memory  
• Power-management circuitry  
• Communication interfaces (UART, I2C, SPI, CAN)   
• Output interfaces for ESCs and servos  

*Servos: Servomotors or servomechanisms are smart motors or controls systems that move to an exact angle, or speed and check their own position to stay accurate.*  

### Autopilot software  

<img src="image-2.png" width="350">  
  
This is the firmware running on the flight-controller hardware.  
It handles:  
• Sensor data processing  
• State estimation  
• PID Control  
• Flight mode management  
• Navigation  
• Motor and servo control  
• Communication and telemetry  

Example: Pixhawk is a flight-controller hardware platform. ArduPilot is autopilot software that can run on compatible Pixhawk hardware.  

# ArduPilot and PX4  

|ArduPilot|PX4|  
|-|-|  
|Open-source autopilot|Open-source autopilot|  
|Supports multicoptors, planes, helicoptors, rovers, and QuadPlanes|Supports multicoptors, fixed-wing aircraft, VTOL and other vehicles|  
|Uses Mission Planner and other compatible ground-control software|Commonly used with QGroundControl|  
|Supports extensive configuration and autonomoous missions|Has a modular software architecture|  

*Modular software architecture is a design approach that divides a software system into smaller, independent and interchangable components (modules), where each module handles a specific function and communicates through well defined interfaces.*  

## ArduPilot vs PX4  

|Parameter|ArduPilot|PX4|  
|-|-|-|  
|Software type|Open-source autopilot|Open-source autopilot|  
|Multirotor support|Yes|Yes|  
|Fixed-wing support|Yes|Yes|  
|VTOL Support|Yes|Yes|  
|Ground station|Mission Planner|QGroundControl|  
|Simulation|SITL|SITL|  

# Flight modes  

A flight mode determines how the autopilot interprets pilot commands and how much autonomous controlit performs.  

## Stabilize  

• Pilot directly commands the aircraft's attitude  
• Autopilot stabilizes roll and pitch  
• Pilot controls throttle  
• No automatic altitude or position hold  
Example: You tilt the control stick right, and the aircraft rolls right while the autopilot limits the attitude.  

## Altitude Hold  

<img src="image-3.png" width="350">  

• Maintains a target altitude using barometer based altitude estimation  
• Pilot controls horizontal movement and attitude.  
• Throttle input is interpreted to adjust the altitude target  
Example: The aircraft maintains its altitude while you move it forward.  

## Loiter  

<img src="image-4.png" width="300">

• Maintains position, altitude and heading when pilot inputs are neutral.  
• Uses GPS and other navigation estimates  
• Pilot can cammand movement manually  
Example: You release the sticks and the drone attemps to remain at the same geographical position  

## Auto  

<img src="image-5.png" width="300">

• Executes a pre-programmed mission  
• Follows uploaded waypoints  
• Manages navigationo and mission progression automatically  
Example: The drone takes off, follows five waypoints and returns according to its programmed mission.  

## Guided  

<img src="image-6.png" width="300">

• Allows an external operator or comapanion computer to command the vehicle  
• Commands can include position, velocity or other supported movement targets  
• The autopilot handles the underlying stabilization and navigation  
Example: A Python program sends a command through MAVLink asking the drone to fly to a particular coordinate.  

# Sensor inputs, Control processing and Actuator outputs  

## Sensor inputs  

The flight ocntroller receives information about the aircraft's physical condition.  

|Sensor|What it measures|Why it matters|  
|-|-|-|  
|Accelerometer|Linear acceleration|Motion and attitude estimation|  
|Gyroscope|Angular velocity|Roll, pitch and yaw rates|  
|Magnetometer|Magnetic field|Heading estimation|  
|Barometer|Atmospheric pressure|Altitude estimation|  
|GPS|Position,velocity and time|Navigation and position holding|  

The autopilot combines measurements from different sensors to estimate the aircraft's state.  

## Control processing  

The flight controller processes the measurements through several logical stages.  

1. **Sensor fusion:** Combines sensor measurements to reduce uncertainity.  
2. **State estimation:** Estimates roll, pitch, yaw, altitude, position and velocity.  
3. **Flight-mode logic:** Determines what the aircraft should do.  
4. **PID control:** Calculates corrections based on the difference between desired and measured behavior.  
5. **Control allocation:** Converts the requested aircraft forces and moments into individual motor and servo commands.  

## Actuator outputs  

The flight controller sends commands to the aircraft's actuators.  
• ESCs control BLDC motor speed    
• Motors generate thrust 
• Servos move control surfaces or tilt mechanisms  
• Control surfaces generate aerodynamic forces and moments  

# Flight control architecture  

<img src="image-7.png" width="300">  

Understanding the complete process:  
1. The gyroscope detects angular movement.  
2. The accelerometer provides additional acceleration measurements.  
3. Sensor fusion estimates the aircraft's attitude.  
4. The controller comapres the estimated attitude with the desired attitude.  
5. PID controllers calculate the required correction.  
6. Control allocation determines how individual motors should respond.  
7. ESCs receive updated commands.  
8. Motors adjust their thrust.  
9. The aircraft returns towards the desired attitude.  

This is a closed-loop flight control system.  