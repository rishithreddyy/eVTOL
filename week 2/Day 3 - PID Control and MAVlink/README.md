**PID Control and MAVLink**  

# Feedback Control  

## What is a control system?  
  
A control system is a system that manages the behavior of a machine or process to achieve a desired outcome.  
Consider the drone hovering in the air.  
You want it to maintain a roll angle of 0<sup>°</sup>  
However, wind causes the aircraft to tilt 8<sup>°</sup>  
The flight controller must detect this deviation and generate corrections to bring the aircraft back to the desired orientation.  
This is the purpose of a control system. 
There are two fundamental types.  
• Open-loop control  
• Closed-loop control  

### Open-loop control  
  
An open-loop control system produces an output without using feedback about the actual result.  
Input/commmand → Controller → Aircraft/output  

Example: You command a motor to operate at a particular speed.  
The controller sends a fixed command without measuring whether the motor actually achieved that speed.  
If the motor experiences an unexpected load, its actual speed may change without the controller correcting it.  

### Closed-loop control  

<img src="image-2.png" width="350">  
  
A closed-loop system continuously measures the output and compares it with the desired value.  
Desired value/Setpoint → Controller → Aircraft → Measured output/Feedback  
The measured output is fed back to the controller and compared with the setpoint.  
Example: You command the drone to maintain a roll angle of 0<sup>°</sup>.  
The gyroscope and attitude estimator provide the current estimated roll angle.  
The controller calculates the error and adjusts motor outputs to correct the drone's attitude.  
**UAV flight stabilization primarily relies on closed-loop control**  

## Setpoint, Measured value and Error  

1. **Setpoint**  
The setpoint is the desired value that the system is trying to achieve.  
Example: Desired roll angle = 0<sup>°</sup>.  

2. **Measured value**  
This is the actual or estimated value obtained from the aircraft's sensors and state estimator.  
Example: Measured roll angle = 8<sup>°</sup>.  

3. **Error**  
Error is the difference between the desired value and the measured value.  
**e(t) = SP(t) - PV(t)**  
• SP = Setpoint  
• PV = Process variable/measured value  
The controller uses this error to calculate the required correction.  

# PID Control  

PID: Proportional Integral Derivative  
A PID controller calculates a control output using the present error, accumulated past error and rate of change of error.  
**u(t) = K<sub>P</sub>e(t) + K<sub>I</sub>$\int_{0}^{t} e(τ)dτ$  + K<sub>D</sub> $\frac{de(t)}{dt}$**  
• u(t) - Controller output  
• e(t) - Error  
• K<sub>P</sub> - Proportional gain  
• K<sub>I</sub> - Integral gain  
• K<sub>D</sub> - Derivative gain  

##  Proportional Control(P)  

<img src="image.png"  width="300">  

The proportional controller produces an output proportional to the current error.  
**P = K<sub>P</sub> x e(t)**  
• K<sub>P</sub> = Proportional gain
• e(t) = current error  

**What happens when you increase K<sub>P</sub>?**  
• The controller responds more strongly to errors.  
• The aircraft can correct deviations faster.  
• Excessively high gain can cause oscillations and instability.  

## Integarl Control(I)  

<img src="image-1.png" width="350">  

The integral controller considers the accumulation of error over time.  
**K<sub>I</sub>$\int_{0}^{t} e(τ)dτ$**  

### Why do we need integral control?  
  
Imagine the drone is suppoded to maintain a particular attitude, but a persistent disturbance causes a small error to remain.  
The proportional controller may produce a correction, but that correction might not be sufficient to eliminate the remaining error.  
The integral controller accumulates the error over time and increases its contribution until the persistent error is corrected.  

**What happens when you increase K<sub>I</sub>?**  
• Persistent errors can be corrected more strongly.  
• Steady state error can be reduced.  
• Excessively high gain can produce oscillations and slow recovery.  

**What is integral windup?**  
Suppose the controller continuously accumulates error, but the motors have already reached their maximum output.  
The integral term may continue increasing even though the actuator cannot provide more correction.  
This is called integral windup.  
Anti-windup mechanisms prevent the integral term from accumulating uncontrollably.  

## Derivative Control(D)  

The derivative controller considers how quickly the error is changing.  
**D=K<sub>D</sub> $\frac{de(t)}{dt}$**  
  
### Why do we need derivative control?  
  
Imagine the drone is rotating rapidly towards the right.  
Even if the aircraft has not yet deviated significantly from its desired angle, its rate of rotation maybe high.  
A controller that only considers the current error might not respond adequately to this rapid movement.  
Derivative control considers the rate of change and provides damping.  
  
### What happens when you increase K<sub>D</sub>?  
  
• Damping generally increase.  
• Rapid chnages can be counteracted more strongly.  
• Oscillatioons can be reduced  
• Excessively high derivative gain can amplify sensor noise.  

## How P, I, and D work together?  

The aircraft is commanded to maintaon a roll angle of 0<sup>°</sup>.  
A disturbance causes it to tilt.  

|PID component|What it considers|Role|  
|-|-|-|  
|P|Current error|Produces immediate correction|  
|I|Accumulated error|Corrects persistent errors|  
|D|Rate of error chnage|Provides damping and counters rapid changes|  

The three combinations are added together to calculate the controller output.  

**IMPORTANT: PID is not the same as motor mixing**  

A PID Controller calculates the required correction for an axis.  
A separate control-allocation or motor-mixing stage translates the required roll, pitch, yaw and thrust commands into individual motor, outputs.  
For a quadcoptor, a roll correction typically requires different thrust commands across the left and right sides of the aircraft.  

# Why do flight controllers use PID control?  

A UAV is inherently unstable in certain operating configurations, particularly during multirotor flight.  
Even small disturbances can change its attitude.  
Without continuous feedback and correction, the aircraft may not maintain its desired orientation.  
  
PID controlers help the aircraft:  
1. Maintain stable roll,pitch, and yaw behaviour.  
2. Respond to wind disturbances.  
3. Track commanded angular rates and attitudes.  
4. Maintain desired altitude and position through higher-level control loops.  
5 .  Execute controlled movements.  

**Important engineering distinction**  
Autopilots do not directly use just one PID controller.  
They commonly use cascaded control loops.  
For example, in an attitude-control architecture:  
Desired attitude → Attitude controller → Rate controller → Control allocation → Motors  
Feedback from attitude estimation and gyroscope measurements closes the loops.  
This is called a cascaded control structure.  
ArduPilot uses multiple controllers for different control objectives. We will encounter their parameters when working with SITL and flight logs.  

# MAVLink Communication  
  
## What is MAVLink?  
  
<img src="image-3.png" width="350">  
  
MAVLink stands for Micro Air Vehicle Link.  
It is a lightweight communication protocol designed for communication between UAV components and external systems.  
It allows devices and software such as:  
• Flight controllers  
• Ground Control Stations(GCS)  
• Companion cpmputers  
• Telemetry radios  
• Navigation and monitoring systems  
to exchange information.  

### Why is MAVLink necessary?  
  
Consider the aircraft executing an autonomous mission.  
You want your laptop to:  
• Monitor the aircraft's position  
• Read its altitude 
• Check battery voltage  
• Change flight modes 
• Upload mission waypoints 
• Send navigation commands  

**How does laptop communicate with the flight controller?**  
It uses a communication protocol such as MAVLink.  
The flight controller can send information to the laptop, and the laptop can send commands back.  
This is bidirectional communication.  

## MAVLink Communication Architecture  
  
<img src="image-4.png" width="350">  
  
Components:  
  
1. **Flight controller:** Runs ArduPilot and processes flight control information.  
2. **Telemetry radio:** Provides a communication link between the aircraft and the ground station.  
3. **Ground Control Station:** A computer application that allows an operator to monitor and control the aircraft.  
Examples: Mission Planner and QGroundControl  
4. **Companion computer:** An external computing device that can execute more complex applications.  
Examples: Raspberry Pi and NVIDIA Jetson  
5. **MAVLink:** The protocol that allows these components to exchange structured information.  

## MAVLink messages  
  
MAVLink communicates using structured packets called messages.  
Each message has a defined purpose and structure.  
Example:  
|MAVLink message|Purpose|  
|-|-|  
|HEARTBEAT|Indicates system presence and status|  
|GLOBAL_POSITION_INT|Provides global position information|  
|ATTITUDE|Provides roll, pitch and yaw|  
|SYS_STATUS|Provides system status and bettery related information|   
|GPS_RAW_INT|Provides raw GPS related measurements|  
|VFR_HUD|Provides flight display information such as altitude and ground speed|  
  
*GPS_RAW_INT provides raw, unfiltered data directly from the GPS receiver, whereas GLOBAL_POSITION_INT provides the flight controller's smoothed, sensor-fused position estimate.*  
  
## MAVLink commands and acknowledgements  
  
Messages and commands are not exactly the same.  
A command requests that a system perform an action.  
For example:  
• A message tells the ground station that the aircraft is currently at a certain altitude.  
• A command asks the aircraft to change its flight mode.  

### How does command acknowledgement work?  
  
Consider an external computer requesting a mode change.  
The general process is:  
1. Companion computer sends a command.  
2. Flight controller receives the command  
3. FLight controller checks whether the command can be processed  
4. Flight controller sends an acknowledgement.  
5. Companion computer interprets the acknowledgement.  

MAVLink provides a message called **COMMAND_ACK** for acknowledging commands.  
An acknowledgement may indicate acceptance, rejection, temporary rejection or other command processing outcomes.  
Example:  
Suppose the companion computer requests a flight mode change.  
The command is transmitted through MAVLink.  
The flight controller processes it and sends an acknowledgement.  
The external computer can then determine whether the request was accepted.  

*IMPORTANT: An accepted command does not necessarily mean the requested physical operation has already completed. For example, accepting an arming request is not the same as confirming that the aircraft has successfully armed.*  

## MAVLink communication methods  
  
|Communication|Description|Example|  
|-|-|-|  
|Serial|Data transmitted through a serial interface|Flight controller UART|  
|UDP|Connectionless network communication|SITL to Mission Planner|  
|TCP|Connection oriented network communication|Network based MAVLink connection|  

*SITL - Software in the Loop*  
  
### Serial Communication  
Serial communication transfers data sequentially over a communication interface.  
Flight controllers commonly use UART interfaces for telemetry communication.  
Exmaple: UART port - Telemetry radio  

### UDP  
UDP stands for User Datagram Protocol  
It transmits packets over a network without establishing a connection like TCP.  
It is commonly used for SITL communication.  
Example:  ArduPilot SITL → UDP → Mission Planner  

### TCP  
TCP stands for Transmission Control Protocol  
It establishes a connection and provides ordered, reliable byte stream delivery.  
It can also be used for MAVLink communication.  
  
## How PID and MAVLink work together?  

1. A companion computer or GCS sends a navigation command through MAVLink.  
2. ArduPilot receives and processes the command.  
3. The navigation system determines the desired position and movement.  
4. The control system generates the desired attitude and angular rates.  
5. PID controllers calculate corrections. 
6. Control allocation generates motor and servo commands.  
7. The aircraft moves.  
8. Sensor measurements provide feedback.  
9. MAVLink can transmit updated telemetry to the GCS.  

# PID Simulator  

https://pknessness.github.io/pid_sim/pid.html  

**Experiment-1: Increase K<sub>p</sub> keeping others 0**  
Increasing the proportional gain made the system respond faster and reduced the steady-state error. However, excessive proportional gain caused increased overshoot and oscillations. This demonstrates that the proportional controller improves response speed but can reduce system stability when its gain is too high.  

**Experiment-2: Increase K<sub>i</sub>, keep K<sub>p</sub> constant and K<sub>d</sub>=0**  
Increasing the integral gain caused the controller to accumulate past errors and produce a stronger corrective response. However, the selected integral gain resulted in significant overshoot and sustained oscillations. The system did not settle at the desired setpoint, demonstrating that excessive integral gain can reduce system stability and may cause integral windup.  

**Experiment-3: Increase K<sub>d</sub>, keep K<sub>p</sub> constant and K<sub>i</sub>=0**  
Increasing the derivative gain introduced a strong response to the rate of change of error. Although the system eventually approached the desired setpoint with very little overshoot, the control output exhibited significant oscillations. This demonstrates that excessive derivative gain can produce an erratic control signal and increase stabilization time.  

**Experiment-4: High K<sub>p</sub> keeping others 0**  
Increasing the proportional gain to 5 strengthened the controller's response to the instantaneous error. The system reached the desired setpoint with very little overshoot and maintained a relatively stable response.  

**Experiment-5: Adjust all 3 values simultaneously**  
In the combined PID experiment, proportional, integral and derivative gains were activated simultaneously. The proportional term responded to the instantaneous error, the integral term accumulated past errors, and the derivative term responded to the rate of error change. The system reached and stabilized around the desired setpoint of 100. The control output exhibited relatively small fluctuations, demonstrating the combined effect of the three PID components.  