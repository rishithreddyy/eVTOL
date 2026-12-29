**Python and pymavlink**  

# Understanding Python and pymavlink  

## What is pymavlink?  

pymavlink is a Python library that allows Python programs to communicate with vehicles using MAVLink protocol.  
Instead of relying on Mission Planner to display information, you write your own Python program to retrieve it.  
Example: Program will be able to do  
• Connect to ArduPilot SITL  
• Recive vehicle heartbeat messages  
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
 rmed = bool(msg.base_mode & mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED)  
This checks the armed-state bit in the heartbeat's base_mode field.  

**Flight mode**  
The flight mode tells us which control mode the autopilot is currently operating in.  
Example:STABILIZE, ALT_HOLD, LOITER, GUIDED, AUTO  

In pymavlink, we can receive message using:  
mode = mavutil.mode_string_v10(msg)  
This converts the heartbeat's mode information into a readable flight-mode name.  

# Practical Task  
1. Type **python -c "from pymavlink import mavutil; print('pymavlink installed successfully')"** in ubuntu  
2. In another ubuntu terminal execute **cd ~/ardupilot/ArduCopter**  
3. **../Tools/autotest/sim_vehicle.py --console --map**  
4. In the python terminal create a python file **cd ~**  
5. **nano mavlink_connection.py**  
6. Type the code 
from pymavlink import mavutil  

# Connect to ArduPilot SITL  
master = mavutil.mavlink_connection(  
    'udpin:0.0.0.0:14551'  
)  

print("Waiting for vehicle heartbeat")  

# Receive heartbeat  
master.wait_heartbeat()  

print("Connection established")  

# Display vehicle identification  
print("System ID:", master.target_system)  
print("Component ID:", master.target_component)  

7. Save the file - Ctrl+O, enter, Ctrl+X  
8. Run the program **python mavlink_connection.py**  
9. Expected output   
Waiting for vehicle heartbeat  

Connection established    
System ID: 1  
Component ID: 0
10. Now also display armed state and flight mode  
11. Open nano ~/mavlink_connection.py  
12. Replace the code with  
from pymavlink import mavutil  

# Connect to ArduPilot SITL  
master = mavutil.mavlink_connection(  
    'udpin:0.0.0.0:14551'  
)  

print("Waiting for vehicle heartbeat")  

# Receive heartbeat  
master.wait_heartbeat()  

print("Connection established")  

# Display vehicle identification  
print("System ID:", master.target_system)  
print("Component ID:", master.target_component)  
# Display vehicle status  
while True:  

    msg = master.recv_match(  
        type='HEARTBEAT',  
        blocking=True  
    )  

    if msg:  

        # Check armed state  
        armed = bool(  
            msg.base_mode &  
            mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED  
        )  

        # Read flight mode  
        mode = mavutil.mode_string_v10(msg)  

        print("\nVehicle Status")  
        print("Armed State:", "ARMED" if armed else "DISARMED")  
        print("Flight Mode:", mode)  
13. Save the file - Ctrl+O, enter, Ctrl+X  
14. Connection established  
System ID: 1  
Component ID: 0  

Vehicle Status  
Armed State: DISARMED  
Flight Mode: STABILIZE  
*the last three lines repeats again and again*  