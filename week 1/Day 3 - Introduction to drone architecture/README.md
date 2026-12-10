**Day 3 - Intrduction to Drone Architecture**

# Drone Architecture  

<img src="image.png" alt="img" width="350">  

Drone architecture can be divident into five major subsystems:  
1. **Flight Control** - Determines how the aircraft should respond  
2. **Sensors and navigation** - Measures aircraft movement and position  
3. **Propulsion** - Generates the force required for flight  
4. **Power distribution** - Supplies electrical energy  
5. **Communication** - Connects the aircrat to external systems  

## Flight Controller  

<img src="image-1.png" alt="img" width="350">  

The flight controller is the central computing unit of a drone. *Aircraft's brain*  
It receives information from the sensors, processes the aircratf's current state, compares it with the desired state and generates commands for the propulsion system.  
Eg - You want the drone to climb  
1. You provide a climb command through thr remote controller ot an autonomous mission  
2. The flight controller receives the command  
3. It determines the required response  
4. It calculates the necessary motor outputs  
5. It sends commands to the ESCs  
6. The ESCs control motor speed 
7. The resulting thrust makes the aircraft climb  

### What does a flight controller consists of?  

• Microprocessor or Microcontroller  
• IMU Sensors  
• Barometer  
• Memory  
• Communication interfaces  
• Power monitoring interfaces  
• Sensor and actuator connections  
Some flight controllers have integrated sensors while others support external sensors.  

### Hardware vs Software  

|Hardware| Software | 
| ------ | -------- |
|Physical electronic board| Programs running on the board|
|Prodessor| FLight-control algorithms|
|IMU Sensors| Sensor processing| 
|Communication interfaces| Navigation and mission logic| 
|Output interfaces| Motor control logic|  

Example:  
Pixhawk is flight-controller hardware platform.  
ArduPilot is a autopilot software that can run on compatible hardware.  

## IMU and Navigation Sensors  

The flight controller cannot control the aircraft efficiently without knowing what the aircraft is doing. This is where sensors become important.  

### IMU  

IMU - Ineertial Measurement Unit  
It measures the aircraft's movement and rotational behaviour.  
A typical six-axis IMU contains:  
•Three-axis accelerometer  
•Three-axis gyroscope  

#### A. Accelerometer  

<img src="image-2.png" alt="img" width="350">  

An accelerometer measures specific force along three axes:  
• X-axis  
• Y-axis  
• Z-axis  
It helps estimate acceleration and orientation relative to gravity when the aircraft is not undergoing significant dynamic acceleration.  

#### B. Gyroscope  

<img src="image-3.png" width="350">  

A gyroscope measures angular velocity along three axes:  
• X-axis  
• Y-axis  
• Z-axis  

Neither sensor provides a complete, reliable description of aircraft orientation. The flight controller combines their measurements through sensor fusion.  

### Navigation sensors  

1. **GPS/GNSS**  
GPS - Global Positioning System  
GNSS - Global Navigation Satellite System    
GPS is a satellite based positioning system.  
A drone uses GNSS information to estimate its geographical position and velocity.  
It is important for:  
Waypoint Navigation  
Return to home functions  
Autonomous missions  
Position monitoring  

2. **Magnetometer**  
The Magnetometer measures the surrounding magnetic field.  
It helps estimate heading relative to Earth's magnetic field.  

3. **Barometer**  
A barometer measures atmospheric pressure.  
The flight controller uses pressure changes to estimate altitude changes.  

## BLDC Motors, ESCs and Propellers  

### 1. BLDC Motor  

BLDC - Brushless Direct Current Motor  
It converts electrical energy into mechanical rotational energy.  
In a drone, the motor rotates a propeller, which accelerates air and generates thrust.  

<img src="image-4.png" width="350">  

A typical drone BLDC motor consists of:  
**Stator** - Stationary part containing windings.  
**Rotor** - Rotating part containing permanent magnets.  
**Shaft** - Transfers rotational motion.  
**Bearing** - Allow smooth rotation.  
The motor operates using interactions between magnetic fields produced by the stator windings and permanent magnets in the rotor.  
Unlike brushed motors, BLDC motors do not use mechanical brushes for communication.  

### 2. Electronic Speed Controller (ESCs)  

<img src="image-5.png" width="350">  

An ESC controls the speed of a BLDC motor.  

#### Why do we need an ESC?  
A battery provides DC electrical power, whereas a typical three-phase BLDC motor has stationary coils that must be switched on and off in a timed sequence to keep its magnets spinning. Without that timed switching, the motor won't spin continuously.  
Inside the ESC, high-speed switches (usually MOSFETs) chop the steady DC power and route it across the three motor phases in a rotating sequence, creating a moving magnetic field that pulls the rotor around.  

Its responsibilities include:  
1. Receiving motor commands from the flight controller.  
2. Switching current through the motor's three phases.  
3. Controlling motor speed.  
4. Responding to changes in throttle commands.  

#### How does the flight controller communicate with an ESC?  
A flight controller sends a motor command using a supported control protocol.  
The ESC interprets the command and controls the motor.  
**An important distinction:** The flight controller generally sends a speed or throttle related command, not a direct command specifying the motor's exact rotational speed. The relationship between command and RPM depends on the motor, ESC, propeller and operating conditions.  

### 3. Propeller  

<img src="image-6.png" width="350">  

A propeller converts motor rotation into thrust by accelerating air.  

Two important propeller specifications are:  
1. **Diameter** 
The diameter is the distance across the circle swept by the rotating propeller.  
Larger diameter properllers can potentially move more air, but they also impose different torque and power requirements.  
2. **Pitch**  
Pitch describes the theoretical distance a propeller would advance in one revolution through an ideal medium without slip.  
Actual forward movement is affected by aerodynamic conditions and propeller slip.  

#### How do the three components work together?  

*Flight controller* - Generates motor command  →  *ESC* - Controls three-phase motor current  →  *BLDC Motor* Produces rotational motion  →  *Propeller* - Accelerates air and generates thrust.    

## Battery and Power Distribution  

### 1. Battery  

<img src="image-7.png" width="350">  

The battery supplies the electrical energy required by the aircraft.  
Most conventional electric drones uses Lithium-Polymer (LiPo) batteries because of their relatively high energy-to-weight ratio and ability to supply high currents.  

*Energy to weight ratio - how much electrical energy a battery stores per unit weight*  

The battery supplies power to: 
• ESCs and propulsion motors  
• Flight controller  
• GPS and navigation sensors  
• Telemetry equipment  
• Other onboard electronics  

### 2. Power Distribution Board (PDB)  

<img src="image-8.png" width="350">  

A PDB distributes electrical power from the battery to different components.  
Eg - Battery   →  ESCs  →  Motors  

#### Why do we need voltage regulators?  

Different electronic components operate at different voltage levels.  
A voltage regulator convets an input voltage into a suitable regulated output.  
Common types include:  
• Buck converter: Steps voltage down  
• Boost converte: Steps voltage up  
• Buck-boost converter: Can step voltage up or down  

## Telemetry, GCS and GPS  

### 1. Telemetry  

Telemetry is the proces of transmitting measurements and status information from the aircraft to an external monitoring system.  
A telemetry system generally involves:  
• An onboard telemetry radio  
• A ground side telemetry radio  
• Communication interfaces  
• Software to interpret the transmitted information  

### 2. Ground Control Station (GCS)  

<img src="image-9.png" width="350">  

A GCS is the software interface used to monitor and interact with an aircraft.  

### How does the complete communication system work?  

1. The operator creates a waypoint mission in the GCS  
2. The mission is transmitted to the aircraft  
3. The flight controller receives the mission  
4. The autopilot exectues the mission using navigation and sensor information  
5. Telemetry is transmitted back to the GCS  
6. The operator monitors the aircraft's progres  

### 3. Global Positioning System (GPS)  

GPS is a satellite based navigation system developed and operated by the United States.  
A GPS receiver on a drone receives signals transmitted by the satellites and uses them to calculate its geographical position.  

## Power Flow vs Data Flow  

**Power Flow** - movement of electrical energy between components.  
Eg - Battery → Power distbution → ESCs → Motors  

**Data FLow** - movement of commands, measurements and information.  
Eg - Sensors → FLight controller → ESCs  

## UAV System Architecture  


                 GROUND CONTROL STATION  
                          |  
                       Telemetry  
                          |  
                  TELEMETRY MODULE  
                          |  
                          v  
+------------------------------------------------+  
|                  FLIGHT CONTROLLER             |  
|                                                |  
|  +-----------+   +-------------------------+   |  
|  |    IMU    |-->|                         |   |  
|  +-----------+   |                         |   |  
|                  |    AUTOPILOT SOFTWARE   |   |  
|  +-----------+   |                         |   |  
|  |    GPS    |-->|                         |   |  
|  +-----------+   |                         |   |  
|                  +-------------------------+   |  
|                              |                 |  
+------------------------------|-----------------+  
                               |   
                        Motor Commands  
                               |  
                  +------------+------------+  
                  |            |            |  
                 ESC 1        ESC 2        ESC 3...  
                  |            |            |  
                Motor 1      Motor 2      Motor 3...  
                  |            |            |  
               Propeller    Propeller    Propeller  
  
BATTERY  
   |  
   v  
POWER DISTRIBUTION  
   |  
   +----> ESCs  
   |  
   +----> Voltage Regulators  
                 |  
                 +----> Flight Controller  
                 +----> GPS / Sensors  
                 +----> Telemetry  
