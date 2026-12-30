**Commands and Vehicle Control**  

# Telemetry versus command messages  

Difference between Day-3 and Day-4  

|Day3-Telemetry|Day4-Vehicle control|  
|-|-|  
|Receives information|Sends commands|  
|Reads altitude|Requests takeoff|  
|Reads flight mode|Changes flight mode|  
|Monitors armed state|Requests arming/disarming|  
|Records data|Executes control operations|  

The communication is bidirectional:  
Python application ⇄ MAVLink protocol ⇄ ArduPilot SITL  

• Python application - Your vehicle-control script  
• MAVLink protocol - Commands, acknowledgements and telemetry  
• ArduPilot SITL - Receives commands and manages simulated aircraft  

For example:  
1. Python requests GUIDED mode.  
2. ArduPilot receives the request.  
3. ArduPilot evaluates whether it can accept the request.  
4. ArduPilot sends a command acknowledgement.  
5. Python checks the actual flight mode to confirm the change.  

# SITL console commands and vehicle parameters  

## SITL Console  
SITL environment uses MAVProxy as its command-line interface.  
Ex: STABILIZE> - This is where we can inspect the simulated vehicle and interact with it.  

|Command|Purpose|  
|-|-|  
|status|Displays vehicle status|  
|mode|Displays or changes flight mode|  
|arm throttle|Requests arming|  
|disarm|Requests disarming|  
|param show|Displays parameters|  
|output|Displays MAVLink output destinations|  

## Vehicle parameters  

Vehicle parameters are configurable settings that determine how ArduPilot operates.  

|Command|Purpose|  
|-|-|  
|ARMING_CHECK|controls pre-arm safety checks|  
|RTL_ALT|return to launch altitude configuration|  
|WPNAV_SPEED|waypoint navigation speed|  
|ANGLE_MAX|maximum permitted lean angle for relevant multicopter modes|  

Parameters are important because the autopilot uses them to determine how the aircraft behaves.  

# Arming/disarming, mode changes and takeoff commands  

## Arming and disarming  

Arming enables the autopilot's motor/actuator arming state, subject to its safety checks.  
Disarming disables that state.  
**MAV_CMD_COMPONENT_ARM_DISARM – Command ID 400**  
The command uses a parameter to indicate the requested state:  
|Parameter 1|	Operation|  
|-|-|  
|1	|Arm|  
|0	|Disarm|  

To arm in py- master.arducopter_arm()  
To disarm in py - master.arducopter_disarm()  

These helper methods send the relevant MAVLink command.   
We must still verify the acknowledgement and actual armed state.  

## Flight-mode changes  

A flight mode determines how the autopilot controls the aircraft.  

|Mode|Purpose|  
|-|-|  
|STABILIZE|Stabilizes attitude using pilot inputs|  
|ALT_HOLD|Maintains altitude|  
|LOITER|Holds position when navigation conditions permit|  
|GUIDED|Allows external navigation commands|  
|AUTO|Executes an uploaded mission|  

In GUIDED mode, an external application can send navigation commands to the autopilot.  
Python - master.set_mode("GUIDED")  

## Takeoff commands  

Once the vehicle is appropriately configured and armed, a takeoff command can request a climb to a specified altitude.  
MAVLink uses: MAV_CMD_NAV_TAKEOFF – Command ID 22.  
master.mav.command_long_send(   
    master.target_system,  
    master.target_component,  
    mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,  
    0,  
    0, 0, 0, 0,  
    0, 0, 10  
)  
The final parameter specifies the requested altitude in metres.  
*Important: Sending a takeoff command does not guarantee that the aircraft will take off. ArduPilot can reject the command if the vehicle is not in an appropriate state or the required conditions are not satisfied. We will verify the result rather than assume success.*  

# Guided mode and Waypoint navigation  

## Guided Mode  

GUIDED mode allows an external controller to provide navigation targets to the autopilot.  
For example, a Python application can request that the simulated aircraft move towards a particular position.  

## Waypoint Navigation  

A waypoint is a predefined geographical location that an aircraft is expected to reach.  
A mission can contain multiple waypoints.  
Example:  
1. Waypoint 1 – Starting position  
2. Waypoint 2 – Navigation target  
3. Waypoint 3 – Second target  
4. Waypoint 4 – Final destination  

# Acknowledgements, Timeouts, Error handling and Safe failure  

When a Python application sends a command, it must not blindly assume that the operation succeeded.  

## Command Acknowledgements  

When Python sends a command, ArduPilot can respond with an acknowledgement indicating its result.  

Common results:  
• ACCEPTED - Command accepted  
• TEMPORARILY_REJECTED - Cannot execute at present  
• DENIED - Command denied  
• UNSUPPORTED - Command not supported  
• FAILED - Command failed  

## Timeout  

A timeout occurs when the expected response does not arrive within the specified time.  
Example:  
Python sends an arming request but does not receive an acknowledgement within three seconds.  
Instead of waiting indefinitely, the program should stop waiting and report the problem.  

## What is a retry mechanism?  

A retry mechanism attempts an operation again when an expected response is missing.  
Example:  
1. Send a request.  
2. Wait for acknowledgement.  
3. If no acknowledgement arrives within three seconds, retry.  
4. Repeat only up to the configured retry limit.  
5. If the response still does not arrive, stop and report failure.  

## Safe Failure  

Safe failure means the program does not continue issuing operations when the expected conditions are not satisfied.  
Example:  
• No heartbeat: do not send commands.  
• Vehicle not in the expected mode: do not issue the next operation.  
• Command rejected: report the rejection.  
• No acknowledgement: stop after bounded retries.  
• Vehicle state does not match the requested state: report failure.  

# Practical Task  

1. In ubuntu type **cd ~/ardupilot/ArduCopter**  
**../Tools/autotest/sim_vehicle.py --console --map**  
2. **status**  
3. **mode**  
4. **param show WPNAV_SPEED**  
5. Open second Ubuntu type **python -c "from pymavlink import mavutil; print('pymavlink ready')"**  
6. **cd ~**  
7. **nano vehicle_control.py**  
8. Type the code:   
from pymavlink import mavutil  
import time  

# Configuration   
CONNECTION = 'udpin:0.0.0.0:14551'  
HEARTBEAT_TIMEOUT = 5  
MAX_RETRIES = 3  

# Establish connection  
try:  
    master = mavutil.mavlink_connection(CONNECTION)  
    print("MAVLink connection initialized")  

except OSError as error:  
    print("Connection error:", error)  
    raise SystemExit(1)  

# Receive heartbeat with bounded retries  
heartbeat_received = False  

for attempt in range(1, MAX_RETRIES + 1):  

    print(f"Waiting for heartbeat: Attempt {attempt}")  

    try:  
        heartbeat = master.wait_heartbeat(  
            timeout=HEARTBEAT_TIMEOUT  
        )  

        if heartbeat is not None:  
            heartbeat_received = True  
            break  

        print("Heartbeat timeout")  

    except Exception as error:  
        print("Heartbeat error:", error)  

    time.sleep(1)  

# Safe failure if heartbeat is unavailable  
if not heartbeat_received:  
    print("ERROR: Maximum retries reached")  
    print("Vehicle connection failed. Stopping program.")  
    master.close()  
    raise SystemExit(1)  

# Display vehicle identification  
print("\nConnection successful!")  
print("System ID:", master.target_system)  
print("Component ID:", master.target_component)  

# Display initial vehicle state  
armed = bool(  
    heartbeat.base_mode &  
    mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED  
)  

mode = mavutil.mode_string_v10(heartbeat)  

print("Armed State:", "ARMED" if armed else "DISARMED")  
print("Flight Mode:", mode)  

master.close()  
9. Save and execute ctrl+O, Enter, Ctrl+X  
10. Execute **python ~/vehicle_control.py**  
11. Open **nano ~/vehicle_control.py**  
12. from pymavlink import mavutil
import time  

CONNECTION = 'udpin:0.0.0.0:14551'  
HEARTBEAT_TIMEOUT = 5  
MAX_RETRIES = 3  

# Establish connection  
master = mavutil.mavlink_connection(CONNECTION)  

print("Waiting for heartbeat...")  

heartbeat = master.wait_heartbeat(  
    timeout=HEARTBEAT_TIMEOUT  
)  

if heartbeat is None:  
    print("ERROR: No heartbeat received. Stopping.")  
    master.close()  
    raise SystemExit(1)  

print("Connected to ArduPilot SITL!")  
print("System ID:", master.target_system)  
print("Component ID:", master.target_component)  


# Function to read current flight mode  
def get_flight_mode():  

    msg = master.recv_match(  
        type='HEARTBEAT',  
        blocking=True,  
        timeout=HEARTBEAT_TIMEOUT  
    )  

    if msg is None:  
        return None  

    return mavutil.mode_string_v10(msg)  


# Check initial mode  
current_mode = get_flight_mode()  

if current_mode is None:  
    print("ERROR: Heartbeat timeout.")  
    master.close()  
    raise SystemExit(1)  

print("Initial Flight Mode:", current_mode)  


# Request GUIDED mode  
if "GUIDED" not in master.mode_mapping():  

    print("ERROR: GUIDED mode unavailable.")  
    master.close()  
    raise SystemExit(1)  

mode_id = master.mode_mapping()["GUIDED"]  

mode_verified = False  

for attempt in range(1, MAX_RETRIES + 1):  

    print(f"Requesting GUIDED mode: Attempt {attempt}")  

    master.set_mode(mode_id)  

    start = time.monotonic()  

    while time.monotonic() - start < HEARTBEAT_TIMEOUT:  

        msg = master.recv_match(  
            type='HEARTBEAT',  
            blocking=True,  
            timeout=1  
        )  

        if msg is None:  
            continue  

        current_mode = mavutil.mode_string_v10(msg)  

        if current_mode == "GUIDED":  
            mode_verified = True  
            break  

    if mode_verified:  
        break  

    print("Mode change not verified. Retrying...")  
    time.sleep(1)  


# Report final result  
if mode_verified:  
    print("SUCCESS: GUIDED mode verified!")  
    print("Current Flight Mode:", current_mode)   

else:  
    print("ERROR: Could not verify GUIDED mode.")  
    print("Stopping further operations.")  

master.close()  
13. Save and execute ctrl+O, Enter, Ctrl+X  
14. **python ~/vehicle_control.py**  
15. In the same way write and execute code for all the required tasks  