**Autonomous Mission Scripting**  

# Waypoint coordinates and Mission sequencing  

An autonomous mission is a predefined sequence of instructions uploaded to the flight controller.  
Once started, the autopilot follows the mission without requiring the operator to manually control every movement.  
A waypoint is a geographic destination specified by latitude, longitude and altitude.  

<img src="image.png" width="350">  

## How waypoint navigation works  
Consider a simple mission with three waypoints:  
1. Takeoff - Vehicle climbs to the specified altitude.  
2. Waypoint 1 - Vehicle navigates to the first GPS coordinate.  
3. Waypoint 2 - Vehicle navigates to the second GPS coordinate.  
4. Waypoint 3 - Vehicle navigates to the third GPS coordinate.  
5. Land - Vehicle performs the landing command.  

The autopilot determines the direction and movement required to reach each waypoint using its navigation sensors and position estimates.  

# Mission commands, upload and execution  

## Mission commands  

ArduPilot uses MAVLink mission commands. Each mission item has a command ID and associated parameters.  

|Command|MAVLink command ID|Purpose|  
|-|-|-|  
|MAV_CMD_NAV_TAKEOFF|22|Take off|  
|MAV_CMD_NAV_WAYPOINT|16|Navigate to a waypoint|  
|MAV_CMD_NAV_LAND|21|Land|  
|MAV_CMD_DO_CHANGE_SPEED|178|Change navigation speed|  
|MAV_CMD_NAV_RETURN_TO_LAUNCH|20|Returu to launch location|  

## Mission Upload  

<img src="image-1.png" width="350">  

The mission upload follows this commuinication sequence:  
1. Python mission script - Defines mission items and their parameters  
2. MISSION_COUNT - Informs autopilot how many mission items will be uploaded  
3. MISSION_REQUEST_INT - Autopilot requests individual mission items  
4. MISSION_ITEM_INT - Python sends the requested mission item  
5. MISSION_ACK - Autopilot confirms whether the upload was accepted  

The important point is that Python does not simply send all waypoints as an unstructured list. It follows the MAVLink mission protocol, responding to the autopilot's requests.  

## Mission execution  

After a successful upload, the mission is stored in the autopilot.  
The execution process is:  
1. Verify the mission has been uploaded.  
2. Check the vehicle's current flight mode and state.  
3. Set the vehicle to AUTO mode.  
4. Start mission execution when the vehicle is appropriately armed and ready.  
5. Monitor mission progress through MAVLink.  
6. Detect when the mission has completed.  

**Important distinction:**  
• GUIDED mode: Python or another controller sends individual navigation targets.  
• AUTO mode: The autopilot follows the uploaded mission sequence.  

# Mission progress monitoring and unexpected states  

Once an autonomous mission starts, the autopilot must continuously track its progress. We also need to detect situations where the mission does not proceed as expected.  
This is particularly important because our Python script should not assume that a mission is successful just because the upload was accepted.  

## Mission progress monitoring  

MAVLink provides several messages that help us monitor mission execution.  

|MAVLink message|Purpose|  
|-|-|  
|MISSION_CURRENT|Reports the current mission sequence number|  
|MISSION_ITEM_REACHED|Reports that a particular mission item has been reached|  
|MISSION_COUNT|Reports the number of mission items|  
|HEARTBEAT|Reports vehicle mode and armed state|  
|GLOBAL_POSITION_INT|Reports vehicle position and relative altitude|  
|STATUSTEXT|Provides autopilot status and warning messages|  

## Unexpected mission states  

A mission may not execute as expected. Our script should recognize these situations.  

|Unexpected state|What it means|What the script should do|  
|-|-|-|  
|Mission upload rejected|Autopilot did not accept the mission|Report upload failure|  
|Vehicle remains disarmed|Vehicle cannot begin normal autonomous flight|Stop mission-start request|  
|Wrong flight mode|Vehicle is not in AUTO|Report mode mismatch|  
|Mission progress stops|Current mission item does not advance|Report possible stall|  
|Heartbeat lost|Communication with autopilot is interrupted|Stop monitoring and report timeout|  
|Mission ends unexpectedly|Mission stops before expected completion|Report actual mission state|  

### Mission completion detection  
We need to distinguish between three situations:  
• Mission running: The autopilot is still executing mission items.
• Mission completed: The autopilot has finished the uploaded sequence.
• Mission interrupted: The mission stopped or the vehicle changed to another state before completion.  

What our final script must demonstrate  
1. Upload a waypoint mission.  
2. Confirm successful mission upload.  
3. Monitor the current mission sequence.  
4. Record vehicle telemetry throughout execution.  
5. Detect mission completion automatically.  
6. Detect unexpected states and report them.  
