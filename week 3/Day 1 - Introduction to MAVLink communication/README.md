**Introduction to MAVLink communication**  

# MAVLink  

MAVLink (Micro Air Vehicle Link) is a lightweight communication protocol used by drones and other unmanned vehicles.  
It allows different components of a UAV to exchnage information.  

• ArduPilot – autopilot software  
• Pixhawk – flight controller hardware
• Mission Planner – Ground Control Station (GCS)  
• Companion computer – an external computer that can run additional programs  
• Sensors – GPS, accelerometer, gyroscope and other devices  

These components need a common communication protocol MAVLink provides that communication mechanism.  

Example:  
Suppose the drone is flying in simulation  
1. ArduPilot calculates the drone's current position.  
2. It generates MAVLink messages containing position information.  
3. Those messages are transmitted through the communication link.  
4. Mission Planner receives the messages.  
5. Mission Planner displays the drone's location on its map.  

**The important distinction:**  
• ArduPilot handles flight-control logic  
• MAVLink handles communication  
• Mission Planner displays information and can send commands.  

## MAVLink architecture  

<img src="image.png" width="350">  

MAVLink follows a message based communication architecture.  
Each participating system sends and receives messages using MAVLink packets.  

**Main componenets**  

|Component|Function|  
|-|-|  
|Autopilot|Generates flight control and vehicle state information|  
|Ground Control Station|Displays telemetry and sends commands|  
|Companion computer|Runs external applications and processes vehicle data|  
|Communication link|Transfers MAVLink packets|  
|Sensors|Provide measurements used by the autopilot|  

**How the architecture works**  

Sensors → ArduPilot Autopilot ⇆ MAVLink communication ⇆ Mission Planner and Companion computer  

1. Sensors: GPS, Accelerometer, Gyroscope, Barometer  
2. ArduPilot Autopilot: Processes sensor data and manages flight control  
3. MAVLink communication: Messages transmitted through serial, UDP or TCP  
4. Mission Planner: Map, telemetry and commands.  
5. Companion computer: Python programs, autonomy and processing  

**Notice that communication is bidirectional**  
Autopilot → GCS/Companion computer  
• Current GPS position  
• Altitude  
• Roll, pitch and yaw  
• Battery voltage  
• Flight mode  

GCS/ Companion computer → Ardupilot  
• Change flight mode  
• Request telemetry  
• Arm or disarm  
• Sends navigation commands  
• Upload missions  

## MAVLink message structure  

MAVLink does not simply transmit random text. It transmits structured packets called messages.  
Each message has a defined message ID and payload structure.  
Example:  
• HEARTBEAT - identifies a communicating system and its status  
• ATTITUDE - provides roll, pitch and yaw  
• GLOBAL_POSITION_INT - provides global position and altitude.  

<img src="image-1.png" width="350">  

|Field|Purpose|  
|-|-|  
|STX|Packet start indicator|  
|LEN|Payload length|  
|Incompatibility flags|Flags that affect packet interpretation|  
|Comapatibility flags|Additional compatibility information|  
|Sequence|Packet sequence number|  
|System ID|Identifies the sending system|    
|Component ID|Identifies the sending component|  
|Message ID|Identidies the message type|  
|Payload|Actual message data|  
|Cheecksum|Detects transmission errors|  
|Signature|Optional packet authentication data|  

**IMPORTANT:**  
• System ID identifis a vehicle or MAVLink system  
• Component ID identifies a component within that system  
• Message ID telss the receiver how to interpret the payload  
• Payload contains the actual values being transmitted.  

# Heartbeat and Telemetry messages  

## Heartbeat message  
A heartbeat is a periodic message sent by a MAVLink system to indicate that it is communicating.  
It provide information such as:  
• System identity  
• Component identity  
• Vehicle type  
• Autopilot type  
• Current system status  
• Base mode and custom mode information  

## Telemetry messages  
Telemetry means information transmitted from the vehicle to another system.  

1. **HEARTBEAT**  
Message ID 0  
Indicates system presence and status.  

2. **GLOBAL_POSITION_INT**  
Message ID 33  
Contains global position information  
• Latitude and Longitude  
• Altitude  
• Relative altitude  
• Ground speed components  

3. **ATTITUDE**  
Message ID 30  
Contains the vehicle's orientation  
• Roll  
• Pitch  
• Yaw  
• Angular velocities  

# Commands and Acknowledgements  

MAVLink is not kinited to sending information. It also allows one system to request actions from another.  
For example, Mission Planner can send an arm command to ArduPilot.  
The general communication sequence is:  
1. Mission Planner - sends a command
2. MAVLink COMMAND_LONG - Command packet transmitted  
3. ArduPilot - Receives and evaluates the command  
4. MAVLink COMMAND_ACK - Returns command result  
5. Mission Planner receives acknowledgement  

**Two message types are important:**  
• COMMAND_LONG (Message ID 76): carries a command and its parameters.  
• COMMAND_ACK (Message ID 77): Communicates the result of the command.  

*Important: An accepted acknowledgement does not necessarily mean the aircraft has completed the requested action. It means the command was accepted for processing.*  

# Serial, UDP and TCP communication  

MAVLink messages need a communication chaneel to travel between devices.  

## Serial communication  

<img src="image-2.png" width="350">  

• Uses physical communication connections.  
• Transmits data sequentially, one bit at a time.  
• Commonly uses UART  
• Used between flight controllers, telemetry radios and companion computers.  
Example: Pixhawk communicating with an external computer through a serial telemetry port.  

## User Dataprogram Protocol (UDP)  

<img src="image-3.png" width="350">  

• Connectionless communication  
• Sends individual datagrams  
• Does not guarantee delivery or ordering  
• Commonly used for MAVLink communication in SITL  

## Transmission Control Protocol (TCP)  

<img src="image-4.png" width="350">  

• Establishes a connection between endpoints.  
• Provides reliable, ordered byte-stream delivery  
• Handles retransmission of lost data  
• Can be used for MAVLink communicaton over IP networks  

**Comparison**  
|Feature|Serial|UDP|TCP|  
|-|-|-|-|  
|Connection|Physical link|Connectionless|Connection-oriented|  
|Reliability|Depends on link/protocol|No delivery guarantee|Relaible delivery|    
|Ordering|Sequential stream|Not guaranteed|Ordered stream|  
|Typical use|Hardware communication|SITL Telemetry|Network communication|  

# Companion computer to autopilot communication  

<img src="image-5.png" width="350">  

A companion computer is an external computing platform that communicates with the flight controller  
Examples:  
• Raspberry Pi  
• NVIDIA Jetson  
• A laptop running a Python application  

The companion computer can execute tasks that complement the autopilot, such as computer vision, object detection, advanced navigation and mission-level decision-making. 

Example:  
• Pixhawk running ArduPilot  
• NVIDIA Jetson running an object-detection program  

The communication could work as:  
1. Jetson receives camera footage  
2. Its computer-vision program detects an object  
3. Jetson processes the detection  
4. Jetson communicates with ArduPilot using MAVLink  
5. ArduPilot evaluates the received command or request  
6. The autopilot continues managing flight stabilization and actuator control.  

# Practical task  

1. Open Ubuntu and Mission Planner 
2. Go to setup and click on advanced 
3. Select MAVLink Inspector and inspects the required messages.  
