**Telemetry monitoring and logging**  

# Telemetry monitoring  

Telemetry monitoring is the process of collecting and observing information about a vehicle while it operates.  
ArduPilot continuously generates information about the simulated aircraft, while Python program will collect that information through MAVLink.  
For example, while the simulated aircraft is moving, we can monitor:  
• Its geographical location.  
• Its altitude.  
• Its speed.  
• Its orientation.  
• Its battery voltage.  
• Its current flight mode.  

**System work flow**  
1. ArduPilot SITL - Generates simulated flight data  
2. MAVLink + pymavlink - Transfers telemetry messages  
3. Python telemtry logger - Extracts, timestamps and processes data  
4. CSV file - Stores measurements and Matplotlib - plots measurements  

## Latitude, longitude and relative altitude  

These parameters tell us where the aircraft is and how high it is flying.  
<img src="image.png" width="350">  
|Parameter|Meaning|Unit|  
|-|-|-|  
|Latitude|North-south geographical position|Degrees|  
|Longitude|East–west geographical position|Degrees|  
|Relative altitude|Height relative to home/reference altitude|Metres|  

In MAVLink, we obtain these values from: GLOBAL_POSITION_INT (Message ID 33)  
Important fields:  
msg.lat  
msg.lon  
msg.relative_alt  
MAVLink represents these values as scaled integers:
• Latitude: divide by 10<sup>7</sup>.  
• Longitude: divide by 10<sup>7</sup>.  
• Relative altitude: divide by 1000.  

## Ground speed and heading  

Ground speed is the speed at which the aircraft moves relative to the ground.  
Heading is the direction in which the aircraft is pointing horizontally, expressed in degrees.  

<img src="image-1.png" width="350">  

|Parameter|Meaning|Unit|  
|-|-|-|  
|groundspeed|Ground speed|$\frac{m}{s}$|  
|heading|Direction of aircraft|Degrees|  
|airspeed|Speed relative to surrounding air|$\frac{m}{s}$|  
|alt|Altitude|metres|  
|climb|Vertical climb rate|$\frac{m}{s}$|  

Ground speed and airspeed are not interchangeable. Wind can cause the two values to differ.  

## Roll, pitch and yaw  

These represent the aircraft's orientation.  

<img src="image-2.png" width="350">  

|Parameter|Meaning|Unit|  
|-|-|-|  
|Roll|Rotation around longitudinal axis|Radians|    
|Pitch|Rotation around lateral axis|Radians|  
|Yaw|Rotation around vertical axis|Radians|  

We obtain these from the ATTITUDE message (Message ID 30).  
msg.roll  
msg.pitch  
msg.yaw  
To convert radians into degrees:  degrees = radians x $\frac{180}{π}$  

## Battery, voltage, armed state and flight mode  
These parameters help us understand the aircraft's operational condition.  
|Parameter|MAVLink source|Meaning|  
|-|-|-|  
|Battery voltage|SYS_STATUS|Battery voltage|  
|Armed state|HEARTBEAT|Whether vehicle is armed|  
|Flight mode|HEARTBEAT|Current operating mode|  

**Battery voltage**  
The SYS_STATUS message (ID 1) contains:  
msg.voltage_battery  
Voltage is generally transmitted in millivolts.  

**Armed state**  
armed = bool(  
    msg.base_mode &  
    mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED  
)  

**Flight mode**  
mode = mavutil.mode_string_v10(msg)  

## CSV logging and timestamps  

A CSV (Comma-Separated Values) file stores information in rows and columns.  
Instead of printing telemetry in the terminal and losing the previous readings, we can save every measurement for later analysis.  
A timestamp tells us exactly when a measurement was recorded.  
We will use Python's datetime module to generate timestamps and the csv module to save the measurements.  
The resulting file will allow us to:  
• Analyse changes in altitude.  
• Observe changes in ground speed.  
• Study aircraft orientation.  
• Monitor battery voltage.  
• Identify unusual behaviour in flight.  

# Practical Task  

1. In ubuntu terminal create a py file **cd ~**  
**nano telemetry_logger.py**   
2. Type the code   
from pymavlink import mavutil  
import csv  
import time  
from datetime import datetime  

# Establish MAVLink connection  
master = mavutil.mavlink_connection(  
    'udpin:0.0.0.0:14551'  
)  

print("Waiting for vehicle heartbeat...")  
master.wait_heartbeat()  

print("Connected to ArduPilot SITL!")  
print("System ID:", master.target_system)  
print("Component ID:", master.target_component)  

# Request telemetry message rates  
master.mav.request_data_stream_send(  
    master.target_system,  
    master.target_component,  
    mavutil.mavlink.MAV_DATA_STREAM_ALL,  
    2,  
    1  
)  

# Create CSV file  
with open("telemetry_log.csv", "w", newline="") as file:  

    writer = csv.writer(file)  

    writer.writerow([  
        "Timestamp",  
        "Latitude",  
        "Longitude",  
        "Relative_Altitude_m",  
        "Ground_Speed_mps",  
        "Heading_deg",  
        "Roll_deg",  
        "Pitch_deg",  
        "Yaw_deg",  
        "Battery_Voltage",  
        "Armed_State",  
        "Flight_Mode"  
    ])  

    print("\nRecording telemetry for 60 seconds...")  
    start_time = time.time()  

    position = None  
    hud = None  
    attitude = None  
    battery = None  
    heartbeat = None  

    while time.time() - start_time < 60:  

        msg = master.recv_match(blocking=True, timeout=1)  

        if msg is None:  
            continue  

        msg_type = msg.get_type()  

        if msg_type == "GLOBAL_POSITION_INT":  
            position = msg  

        elif msg_type == "VFR_HUD":  
            hud = msg  

        elif msg_type == "ATTITUDE":  
            attitude = msg  

        elif msg_type == "SYS_STATUS":  
            battery = msg  

        elif msg_type == "HEARTBEAT":  
            heartbeat = msg  

        # Log when all required messages are available  
        if all(x is not None for x in [  
            position, hud, attitude, battery, heartbeat  
        ]):  

            armed = bool(  
                heartbeat.base_mode &  
                mavutil.mavlink.  MAV_MODE_FLAG_SAFETY_ARMED  
            )  

            mode = mavutil.mode_string_v10(heartbeat)  

            writer.writerow([  
                datetime.now().isoformat   (timespec="seconds"),  
                position.lat / 1e7,  
                position.lon / 1e7,  
                position.relative_alt / 1000,  
                hud.groundspeed,  
                hud.heading,  
                attitude.roll * 180 / 3.14159265,  
                attitude.pitch * 180 / 3.14159265,  
                attitude.yaw * 180 / 3.14159265,  
                battery.voltage_battery / 1000  
                    if battery.voltage_battery != 65535   else "",  
                "ARMED" if armed else "DISARMED",  
                mode  
            ])  

            file.flush()  

            print(  
                f"Altitude: {position.relative_alt /   1000:.2f} m | "  
                f"Speed: {hud.groundspeed:.2f} m/s | "  
                f"Mode: {mode}"  
            )  

print("\n60-second telemetry recording completed!")  
print("File saved as telemetry_log.csv")  
3. Execute the program **python telemetry_logger.py**
4. Output  
60-second telemetry recording completed!  
File saved as telemetry_log.csv  
5. **cd ~** 
6. **ls -lh telemetry_log.csv**   
7. **head -n 5 telemetry_log.csv**, this displays the column headings and first four telemetry records.  
8. **wc -l telemetry_log.csv**, confirms that data has been recorded.  
9. **nano ~/telemetry_plot.py**   
10. import csv  
import matplotlib.pyplot as plt  
from datetime import datetime  

timestamps = []  
altitudes = []  
speeds = []  

with open("/home/rishithreddyy/telemetry_log.csv", "r") as file:  
    reader = csv.DictReader(file)  

    for row in reader:  
        timestamps.append(  
            datetime.fromisoformat(row["Timestamp"])  
        )
        altitudes.append(float(row["Relative_Altitude_m"]))  
        speeds.append(float(row["Ground_Speed_mps"]))  

start = timestamps[0]  

elapsed = [  
    (t - start).total_seconds()  
    for t in timestamps  
]  

# Altitude graph
plt.figure(figsize=(10, 5))  
plt.plot(elapsed, altitudes, marker='.')  
plt.xlabel("Time (seconds)")  
plt.ylabel("Altitude (m)")  
plt.title("UAV Altitude vs Time")  
plt.grid()  
plt.savefig("/home/rishithreddyy/altitude_plot.png")  
plt.close()  

# Ground speed graph  
plt.figure(figsize=(10, 5))  
plt.plot(elapsed, speeds, marker='.')  
plt.xlabel("Time (seconds)")  
plt.ylabel("Ground Speed (m/s)")  
plt.title("UAV Ground Speed vs Time")  
plt.grid()  
plt.savefig("/home/rishithreddyy/ground_speed_plot.png")  
plt.close()  

print("Both graphs generated successfully!")  
11. Save it 
12. Execute **python ~/telemetry_plot.py**  
output: Both graphs generated successfully  
13. If graphs doesn't appear execute  
explorer.exe "$(wslpath -w ~/altitude_plot.png)" and   
explorer.exe "$(wslpath -w ~/ground_speed_plot.png)"  
<img src="ground_speed_plot.png" width ="350">   
<img src="altitude_plot.png" width="350">  