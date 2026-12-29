**QuadPlane and Flight Logs**  
  
# QuadPlane architecture  
  
<img src="image.png" width="350">  
  
A QuadPlane is a hybrid VTOL aircraft combining:  
• A conventional fixed wing aircraft for efficient forward flight  
• Four or more vertical-lift motors for takeoff, hovering and landing.  

## How a QuadPlane works  
  
<img src="image-1.png" width="350">  
  
It has two operating configurations:  
**A. VTOL Configuration**  
• Vertical motors generate lift  
• Aircraft takes off vertically  
• It can hover without a runway  
• It uses multicopter-style flight control  
  
**B. Fixed-wing configuration**  
• Forward propulsion generates thrust  
• Wings generate aerodynamic lift  
• Vertical motors are reduced or stopped, depending on the configuration  
• Aircraft flies efficiently over longer distances.  

# QuadPlane vs conventional Multirotor  
  
• **Multirotor:** An aircraft that generates lift primarily through multiple rotating propellers. A quadcoptor is one type of multirotor.  
• **QuadPlane:** A fixed-wing aircraft eqquiped with additional vertical-lift motors, allowing it to take off and land vertically.  

**Detailed comparison:**  
|Parameter|Multirotor|QuadPlane|  
|-|-|-|  
|Main lift source|Propellers|Wings in cruise, rotors in hover|  
|Wings|Not required|Required|  
|Vertical takeoff|Yes|Yes|  
|Hover capability|Yes|Yes|  
|Forward flight|Rotor-generated thrust|Primarily wing supported flight|  
|Cruise efficiency|Generally lower|Generally higher|  
|Flight controller|Multirotor control|VTOL and fixed-wing control|  
|Transition|Not required|Required|  
|Landing|Vertical|Vertical landing possible|  

## Why does a QuadPlane need wings?  

Consider a drone travelling horizontally.  
A conventional quadcoptor must continuously generate sufficient rotor thrust to support its weight.  
A QuadPlane, however, can accelerate until its wings generate sufficient aerodynamic lift.  
The wings then support most of the aircraft's weight during cruise.  
This reduces the amount of power required for sustained forward flight comapred with a typical multirotor.  

# VTOL Flight modes and transition  

## Flight modes  
|Flight mode|Function|  
|-|-|  
|QSTABILIZE|Manual attitude control in VTOL|  
|QHOVER|Maintains altitude|  
|QLOITER|Maintains position, heading and altitude|  
|QLAND|Vertical landing|  
|QRTL|Return to launch using QuadPlane logic|  
|FBWA|Stabilized fixed wing flight|  
|AUTO|Executes an anutonomous mission|  

## Transition  

Transition is the process of changing from vertical flight to conventional forward flight.  

There are two directions:  
1. Forward transition: VTOL to Fixed-wing  
2. Back transition: Fixed-wing to VTOL  

**Forward Transition**  
1. Aircraft initially hovers using vertical motors.  
2. Forward propulsion accelerates the aircraft.  
3. Airspeed increases  
4. Wings progressively generate lift.  
5. Vertical propulsion is reduced as aerodynamic lift becomes difficult.  
6. Aircraft enters fixed-wing flight.  

**Back Transition**  
1. Aircraft approaches its transition point.  
2. The autopilot initiates the back transition.  
3. Vertical lift motors engage.  
4. Forward speed decreases.
5. Vertical propulsion takes over supporting the aircraft.  
6. Aircraft enters hover and can perform a vertical landing.  

An improperly executed transition can result in insufficient aerodynamic lift, excessive airspeed, loss of altitude or unstable flight.  
The autopilot must coorsinate propulsion, airspeed, altitude aand control surfaces.  

# Hover and Fixed-wing phase  
  
## Hover Phase  

<img src="image-2.png" width="350">  

The hover phase is when the aircraft maintains its position in the air without significant horizontal movement.  

**During this phase:**  
1. Vertical lift motors generate upward thrust.  
2. The flight controller continuously monitors the IMU.  
3. The autopilot estimates aircraft attitude and position 
4. Motor speeds are adjusted to maintain stability.  
5. GPS and other navigation sensors help maintain position when the selected mode supports position hold.  

**Forces acting during hover:**  
• Weight acting downward  
• Vertical rotor thrust acting upward.  

For stable hover: **T<sub>total</sub> = W**  
• T<sub>total</sub> = total vertical thrust  
• W = aircraft weight  

**What controls the aircraft during hover?**  

|Movement|Control mechanism|  
|-|-|  
|Roll|Difference in lift between left and right sides|  
|Pitch|DIfference in lift between front and rear sides|  
|Yaw|Rotor torque differences or other configuration dependent control|  
|Altitude|Total vertical thrust|  
|Posiiton|Navigation and position-control loops|  

## Fixed-wing phase  

<img src="image-3.png" width="350">  

In fixed wing flight, the aircraft moves forward and its wings generate aerodynamic lift.  

**Forces acting during hover:**  
• Lift  
• Weight  
• Thrust  
• Drag  

The lift equation is: **L = $\frac{1}{2}$ x p x V<sup>2</sup> x S x C<sub>L</sub>**  
• L = aerodynamic lift  
• p = air density  
• V = airspeed  
• S = wing area  
• C<sub>L</sub> = lift coffecient  

**What happens to the motors?**  
In a typical lift and cruise QuadPlane:  
• Vertical lift motors are gradually reduced or stopped.  
• The forward propulsion motor provides cruise thrust.  
• Control surfaces such as ailerons, elevator and rudder control aircraft attitude.  
• The wings generate most of the required lift.  

# Inttroduction to flight logs  

A flight log records information generated by thee autopilot during operation.  

<img src="image-4.png" width="350">  

It helps engineers understand:  
• How the aircraft behaved  
• Whether it followed the commmanded flight path  
• Whether the attitude controllers performed correctly  
• Whether sensor measurements were reliable  
• Whether any errors or failsafes occured  

**Important log parameters**  
|Parameter|What it tells|  
|-|-|  
|ATT|Roll, pitch and yaw|  
|GPS|Position, speed and GPS quality|  
|BARO|Pressure and altitude|  
|IMU|Accelerometer ang gyroscope measurements|  
|CTUN|Control and altitude information|  
|BAT|Battery voltage and current|  
|MODE|Flight-mode changes|  
|PM|Autopilot performance information|  

# Practical work  

1. Open Ubuntu and execute **cd ~/ardupilot**  
2. Launch **Tools/autotest/sim_vehicle.py -v ArduPlane -f quadplane --console --map**  
• sim_vehicle.py - Start ArduPilot SITL  
• -v ArduPlane - Uses ArduPlane firmware  
• -f quadplane - Loads the QuadPlane simulation model  
• --console - Opens MAVProxy console  
• --map - Opens the simulation map  
3. Confirm that the ArduPlane simulation has QuadPlane functionality enabled **param show Q_ENABLE** output **Q_ENABLE 1**  