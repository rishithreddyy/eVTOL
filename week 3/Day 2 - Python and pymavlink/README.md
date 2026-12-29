**Python and pymavlink**  

# Understanding Python and pymavlink  

## What is pymavlink?  

pymavlink is a Python library that allows Python programs to communicate with vehicles using MAVLink protocol.  
Instead of relying on Mission Planner to display information, you write your own Python program to retrieve it.  
Example: Program will be able to do  
• Connect to ArduPilot SITL  
• Reeivee vehicle heartbeat messages  
• Identify the connected vehicle  
• Read its flight mode  
• Determine whether the vehicle is armed  
• Read GPS and attitude information  

**How does it work?**  

1. Python program - Your code using pymavlink  
2. MAVLink communication - UDP connection, PORT 14550  
3. ArduPilot SITL - Simulated aircraft and autopilot  

The python program sends requests or receives messages through pymavlink. 
ArduPilot communicates using MAVLink packets.  

## What is Python library?  

A Python library is a collection of pre-writtten functions and modules that you can use in your own programs.  
Example:  
• pymavlink - MAVLink communication  
• NumPy - Numerical calculations  
• Matplotlib - Graphs and visulization  
• OpenCV - Image processing  

### Understanding hearrtbeat messages in Python  

A heartbeat is the first message we will receive from a simulated aircraft.  

In pymavlink, we can receive a heartbeat message using:  
msg = master.recv_match(  
    type='HEARTBEAT',  
    blocking=True  
)  
• master - MAVLink connection object  
• recv_match() - receives a matching MAVLink message  
• type='HEARTBEAT' - Requests a hearbeat message  
• blocking=True - waits until the requested message arrives  
Once received, we can extract information such as:  
msg.get_type() - Returns message type
msg.get_srcSystem() - Source system ID  
msg.get_srcComponent()  - Source component ID  

### Understanding vehicle status and message fields  

**Armed State**  
An armed vehicle is one whose autopilot has enabled its motor/actuator aiming arming state.  
In pymavlink:  
armed = bool(msg.base_mode & mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED)  
This checks the armed-state bit in the heartbeat's base_mode field.  

**Flight mode**  
The flight mode tells us which control mode the autopilot is currently operating in.  
Example:STABILIZE, ALT_HOLD, LOITER, GUIDED, AUTO  

In pymavlink, we can receive message using:  
mode = mavutil.mode_string_v10(msg)  
This converts the heartbeat's mode information into a readable flight-mode name.  

