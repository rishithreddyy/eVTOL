**Navigation sensors**  

UAV navigation is the preocess of determining where an aircraft is, how it is moving, which direction it is facing and where it needs to go.  

The flight controller needs to know:  
1. Current geographical position  
2. Current altitude  
3. Current velocity  
4. Current orientation (roll,pitch and yaw)  
5. Desired poition and orientation  

These measurements and estimates are used by the autopilot to navigate the aircraft.  

# Accelerometer  

<img src="image.png" width="350">  

**What does it measure?**     
  
An accelerometer measures proper acceleration along three perpendicular axes:  
• X-axis: Forward/backward acceleration  
• Y-axis: Left/right acceleration  
• Z-axis: Up/down acceleration  
It is generally a three axis MEMS sensor.  

*MEMS - Micro Electro Mechanical Systems sensor is a microscopic chip based device typically with moving components around 1-100 micrometers that combines tiny mechanical structures and electronics on a silicon substrate to measure physical stimuli like motion, pressure, sound or gas.*  

**How does to work?**  
  
Inside a MEMS accelerometer, there is a tiny movable proof mass suspended by microscopic structures.  
When the aircraft accelerates, the mass experiences an inertial force relative to the sensor housing.  
The resulting displacement changes the capacitance between microscopic electrodes.  
The electronics measure this change and convert it into acceleration values. 

**How is it used in a drone?**  

Consider a quadcopter that tilts forward.  
The accelerometer measures acceleration along its axes, including the effect of gravity. This information helps the flight controller estimate its orientation and motion.  
An accelerometr doesnt directly measure tilt. It can estimate tilt relative to gravity when the aircraft's linear acceleration is sufficiently small.  

**Units:** $\frac{m}{s^2}$  

# Gyroscope  

<img src="image-1.png" width="350">  

A gyroscope measures angular velocity, meaning how quickly the aircraft rotates around its three axes.  
The three axes are:  
|Axis|Rotation|Aircraft movement|  
|-|-|-|  
|X|Roll|Tilting left/right|  
|Y|Pitch|Nose up/down|  
|Z|Yaw|Rotating Clockwise/anticlockwise|  

**How does it work?**  

A MEMS gyroscope contains a microscopic vibrating structure.  
When the sensors rotates, the Coriolis effect causes a measurable change in the movement of this vibrating structure. 
The sensor detects this change and converts it into angular velcoity.  

**How is it used in a drone?**  

Suppose, the drone starts rotating clockwise around its vertical axis.  
The gyroscope detects the yaw rate and provides the information to the flight controller.  
The controller can then calculate the necessary motor or control-surface corrections to regulate the rotation.  

**Units:**  
• Degrees per second ($\frac{°}{s}$)  
• Radians per second ($\frac{rad}{s}$)  

**Important limitation:** Gyroscope drift  
A gyroscope measures angular velocity, not absolute orientation.  
To estimate angular position, the flight controller integrates angular velocity over time.  
However, even a small measurement error accumulates during integration. This produces gyroscope drift.  

For example, if the gyroscope consistently reports a slightly incorrect angular velocity, the estimated orientation gradually deviates from the actual orientation.  
This is one reason why sensor fusion is necessary.  

# Magnetometer  

<img src="image-2.png" width="350">  

A magnetometer measures the magnetic field around the aircraft.  
It generally measures magnetic-field components along three axes.  

**How does it work?**  
Most modern drone magnetometers use magnetoresistive or similar magnetic field measurements.  
The sensor detects changes in electrical properties caused by the surrounding magnetic field and converts them into magnetic-field measurements.  

**How is it used in a drone?**  
The magnetometer helps estimate the aircraft's heading.  
For example:  
• Drone faces north  
• It rotates towards east  
• The magnetometer detects the change in the magnetic field direction  
• The navigation system uses this information to estimate heading  

**Units:** Tesla(T), Microtesla (uT)  
Earth's magnetic field is typically on the order of tens of microteslas.  

**Important limitation**  
Magnetometers are sensitive to magnetic interference.  
Sources include:  
• BLDC motors  
• High-current power cables  
• ESCs  
• Magnetic materials  
• Nearby electrical equipment  
  
**Engineering consideration:** Magnetometer placement and calibration are important. External compass modules are often mounted away from major electrical interference sources.  

# Barometer  

<img src="image-3.png" width="350">  

**What does it measure?**  

A barometer measures atmospheric pressure.  
The flight controller uses chnages in atmospheric pressure to estimate altitude changes.  

**How does it work?**  

A MEMS barometric sensor contains a pressure sensitive structure.  
Atmospheric pressure causes a tiny deformation in this structure, which is converted into an electrical measurement.  
The autopilot then estimates altitude from the measured pressure.  

**How is it used in a drone?**  
Suppose the drone is hoveringn at 20 metres and begins climbing.  
As the drone climbs, atmospheric pressure generally decreases.  
The barometer detects this pressure change, allowing the autopilot to estimate the change in altitude.  

**Important limitation**  
Barometers do not directly measure geometric heiht above the ground.  
Their reading can be affected by:  
• Weather and atmospheric pressure changes  
• Temperature  
• Propeller airflow  
• Pressure fluctuations around the aircraft  

# GPS (Global Positioning System)  

<img src="image-4.png" width="350">  

**What does it measure?**  
  
• Latitude and Longitude  
• Altitude  
• Ground speed  
• Direction of travel, when moving  
• Time  
  
**How does it work?**  
  
GPS satellites continuously transmit signals containing information about their position and transmission time.  
The receiver calculates the distance to multpile satellites using signal travel time.  
With sufficient satellite measurements, it calculates its position using a technique called trilateration.  
A receiver generally needs at least four satellites for a conventional 3D position and receiver clock solution.  

*Trilateration is the math GPS uses to figure out where you are by measuring your distance from multiple satellites.*  

  
**How is it used in a drone?**  

Imagine the drone is executing geographical position.  
The GPS receiver provides its estimated geographical position.  
The autopilot comapares this with the next waypoint and determines the required navigation direction and movement.  

**Important limitation**  

GPS is not a complete aircraft navigation solution.  
It has limitations such as:  
• Position measurement errors  
• Signal blockage  
• Multiple interference  
• Reduced reliability indoors  
• Limited update rates compared with the fast IMU measurements used for attitude control.  
Also GPS derived course over ground is not necessarity the same as the direction the aircraft's nose is facing.  

# Understanding the IMU  

<img src="image-5.png" width="350">  

IMU stands for Inertial Measurement Unit.  

An IMU typically contains:  
• Three-axis accelerometer  
• Three-axis gyroscope  

Some IMUs also include an integrated magnetometer, although magnetometers are often separate components in flight-controller systems.  

**Why combine an accelerometer and gyroscope?**  

Situation A: Accelerometer alone  
• Can provide information about gravity direction when linear acceleration is small.  
• Cannot reliably determine orientation duringn all dynamic aircraft movements.  
• Cannot independently provide reliable rotational rate measurements.  

Situation B: Gyroscope alone  
• Provides accurate short term rotational rate information.  
• Can track rapid changes in aircraft orientation.  
• Accumulated integration errors cause drift.  

Combining both provides a much better estimate  

|Accelerometer|Gyroscope|  
|-|-|  
|Measures acceleration|Measures angular velocity|  
|Helps estimate gravity direction|Tracks rotational movement|  
|Susceptible to dynamic acceleration|Suceptible to accumulated drift|  
|Useful for long-term orientation refernece when conditions permit|Useful for short-term attitude tracking|  

The combination is fundamental to UAV attitude estimation.  

# Sensor fusion  

Sensor fusion is the process of combining measurements from multiple sensors to obtain a more reliable estimate of the aircraft's actual state.  

**Why is sensor fusion necessary?**  

No individual sensor can provide all the information needed for complete aircraft navigation.  

|Sensor|What it provides|What it connaot reliably provide alone|  
|-|-|-|  
|Accelerometer|Acceleration and gravity related information|Complete attitude and position|  
|Gyroscope|Angular velocity|Absolute orientation without drift|  
|Magnetometer|Magnetic field direction|Complete attitude and position|  
|Barometer|Pressure based altitude estimate|Horizontal position|  
|GPS|Position and velocity|Fast,complete attitude estimation|  

This is why flight control uses multiple sensors together.  

## Sensor noise and drift  

### Sensor noise  

Sensor noise refers to unwanted variations in sensor movements that do not represent actual changes in the physical quantity being measured.  

These fluctuations can occur slightly due to:  
• Electrical interference  
• Mechanical vibrations  
• Temperature variations  
• Internal sensor limitations  

If the flight controller treatd every small fluctuations as actual aircraft movement, it may continuously make unnecessary corrections.  
This can cause unstable or insufficient control behavior.  

### Sensor drift  

Drift is the gradual accumulation of measurement error over time.  
The best example is a gyroscope.  
Suppose the actual angular velocity is zero, but the gyroscope reports a small non-zero value.  
When the autopilot integrates this measurement, it gradually calculates an incorrect orientation.  

**Noise vs Drift**  

<img src="image-6.png" width="350">  
  
|Parameter|Noise|Drift|  
|-|-|-|  
|Nature|Random or fluctuating errors|Accumulating or slowly changing error|  
|Behaviour|Short-term measurement variations|Gradual deviation|  
|Example|Vibrations affecting accelerometer readings|Gyroscope orientation estimate slowly becoming inaccurate|  
|Solution|Filtering|Sensor fusion, bias estimation and calibration|  

## Coordinate frames  

A coordinate frame is a reference system used to describe the position, orientation and movement of an object.  
In UAV engineering, two important coordinate frames are:  

### Body Frame  

The body frame is attracted to the aircraft itself.  
It moves and rotates with the aircraft  
A common aerospace convention is:  
• X: Forward/backward  
• Y: Right/Left  
• Z: Up/Down  

<img src="image-7.png" width="350">  

Rotations around these axes:  
• Roll: Rotation aroud X  
• Pitch: Rotation around Y  
• Yaw: Rotation around Z   

### Earth/navigation frame  

The navigation frame is a reference frame associated with the Earth  
• North: X  
• East: Y  
• Down:  Z  
  
<img src="image-8.png" width="350">  
  
The navigation frame helps descibe where the aircraft is moving geographically.  

**Why do we need both?**  
  
Imagine the drone is pointing north but moving east due to a wind disturbance  
• Body frame describes the aircraft's orientation and movement relative to its own axes.  
• Navigation frame describes its movement relative to the Earth  

The autopilot must understand the relationship between these frames to perform navigation and control correctly.  