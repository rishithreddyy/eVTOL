**Embedded sensors and simulation extensions**  

# Microcontroller and IMU fundamentals  

## Microcontroller fundamentals  

A microcontroller (MCU) is a small computer integrated into a single chip.  
It contains:  
• CPU – executes instructions  
• RAM – temporarily stores data  
• Flash memory – stores the program  
• GPIO – connects external electronic components  
• Communication interfaces – allow communication with sensors and other devices  
In UAV, microcontrollers are used to read sensors, process information and communicate with other systems.  

**ESP32 VS Arduino**  

|ESP32|Arduino UNO|  
|-|-|  
|<img src="image.png" width="350">|<img src="image-1.png" width="350">|  
|32-bit processor|6-bit ATmega328P|  
|Wi-Fi and Bluetooth|Simple programming environment|  
|Multiple communication interfaces|GPIO and I2C support|  
|Suitable for sensor integration and IoT|Suitable for basic embedded experiments|  

## IMU fundamentals  

<img src="image-2.png" width="350">  

An IMU (Inertial Measurement Unit) is an electronic sensor system that measures the movement and orientation-related motion of an aircraft.  
A typical 6-axis IMU contains:  
• 3-axis accelerometer  
• 3-axis gyroscope  
Some IMUs also include a magnetometer, giving a 9-axis sensor system.  

### Accelerometer  

An accelerometer measures acceleration along three axes:    
• X-axis: forward/backward acceleration  
• Y-axis: left/right acceleration  
• Z-axis: vertical acceleration  

|Situation|Accelerometer observation|  
|-|-|  
|Stationary and level|Approximately 1g along the vertical axis|  
|Accelerating forward|X-axis measurement changes|  
|Tilting sideways|Gravity distribution across axes changes|  
|Free fall|Magnitude approaches zero|  
An accelerometer can help estimate the drone's tilt because gravity provides a reference direction.  

### Gyroscope  

A gyroscope measures angular velocity, meaning how quickly the aircraft rotates around an axis.  
Its units are degrees per second (°/s) or radians per second.  

<img src="image-3.png" width="350">  

|Axis|Rotation|  
|-|-|  
|Roll(X)|Rotation around the forward axis|  
|Pitch (Y)|Nose moves up or down|  
|Yaw (Z)|Nose rotates left or right|  

# I2C, Sampling, Calibration and Noise  

## I2C  

I2C (Inter-Integrated Circuit) is a serial communication protocol used to connect microcontrollers with sensors and other integrated circuits.  
It uses two communication lines:  
<img src="image-4.png" width="300">  
1. SDA – Serial Data: Carries data between devices.  
2. SCL – Serial Clock: Synchronizes communication.  

**How does it work?**  
Suppose an ESP32 is connected to an MPU6050.  
1. ESP32 acts as the I2C controller.  
2. MPU6050 acts as the target device.  
3. ESP32 sends the sensor's I2C address.  
4. It requests data from particular registers.  
5. MPU6050 returns accelerometer and gyroscope readings.  
The commonly used default 7-bit I2C address of MPU6050 is 0x68 when its AD0 pin is low.  

**Why is I2C important in our UAV?**
Without communication protocols, the microcontroller cannot retrieve sensor information.  
I2C allows the flight-control system or an additional embedded subsystem to communicate with sensors using just two signal lines.  

## Sensor sampling  

Sensor sampling refers to how frequently the microcontroller reads sensor measurements.  
It is generally expressed in Hertz (Hz).  

Why does sampling frequency matter?  
Imagine a drone suddenly tilts.  
• At 10 Hz, the system takes a reading every 100 ms.  
• At 100 Hz, it takes a reading every 10 ms.  
• At 1000 Hz, it takes a reading every 1 ms.  

A higher sampling rate can capture faster changes, but it also increases processing and communication requirements.  
The appropriate sampling frequency depends on sensor bandwidth, control-loop requirements and filtering.  

**Important concept: Nyquist sampling theorem**  

To reconstruct a signal without aliasing, the sampling frequency must be greater than twice the highest frequency present in the signal.
f<sub>s</sub> > 2f<sub>max</sub>  

## Sensor calibaration  

Sensors do not always produce perfectly accurate readings.  
For example, a stationary gyroscope might report:  
• X = 0.4°/s  
• Y = -0.2°/s  
• Z = 0.6°/s  
Even though the drone is not rotating.  
This happens because of sensor bias and other imperfections.  
Calibration helps compensate for these errors.  

Ex: **Gyroscope calibration**  
1. Keep the IMU stationary  
2. Collect several readings  
3. Calculate the average reading for each axis  
4. Treat those averages as bias values
5. Subtract the bias from subsequent measurements  
**Corrected gyro = Raw gyro - Gyro bias**  

## Sensor noise  

Sensor noise refers to unwanted variations in sensor readings that do not represent actual movement.  
Consider a stationary drone:  
Its gyroscope might report:  
0.2  
0.4  
0.1  
0.3  
0.5  
0.2  
Ideally, its rotational velocity should be zero.  
Common sources include:  
• Electronic noise  
• Mechanical vibrations from motors  
• Temperature variations  
• Sensor imperfections  
• Electrical interference  

Why is this a problem?  
The flight controller uses sensor measurements to determine the aircraft's attitude and movement.  
If the sensor readings are noisy, the estimated movement can become inaccurate, potentially affecting flight-control performance.  

# Difference between Raw sensor measurements and Autopilot state estimates

Raw sensor measurements are the direct readings obtained from sensors.  
Autopilot state estimates are calculated values obtained after processing and combining sensor information.  

|Parameter|Raw measurement|State estimate|  
|-|-|-|  
|Acceleration|Accelerometer readings|Estimated motion|  
|Angular motion|Gyroscope readings|Estimated attitude changes|  
|Orientation|Individual sensor outputs|Estimated roll, pitch and yaw|  
|Position|GPS measurements|Estimated position|  
|Altitude|Barometer measurement|Estimated altitude|  

**How does ArduPilot use these?**  
ArduPilot uses an Extended Kalman Filter (EKF) to combine information from different sensors.  
1. Raw sensor inputs  
2. EKF – Sensor fusion and state estimation  
3. Estimated aircraft state - Position, Velocity, Attitude, Altitude  
4. Flight control algorithms  

# Practical Tasks

## 1. Obtaining sensor readings using python simulation  

1. making directory **mkdir -p ~/week3_day6**
2. changing directory to **cd ~/week3_day6**  
3. nano sensor_simulation.py  
4. import csv  
import math  
import random  
import time  
#Sensor simulation settings  
SAMPLE_RATE = 100  
DURATION = 10  
TOTAL_SAMPLES = SAMPLE_RATE * DURATION  

with open("imu_readings.csv", "w", newline="") as file:  
    writer = csv.writer(file)  
    writer.writerow([  
        "Time",  
        "Accel_X",  
        "Accel_Y",  
        "Accel_Z",  
        "Gyro_X",  
        "Gyro_Y",  
        "Gyro_Z"  
    ])  

    for i in range(TOTAL_SAMPLES):  
        t = i / SAMPLE_RATE  

        # Simulated accelerometer readings (g)  
        accel_x = 0.2 * math.sin(t) + random.gauss(0, 0.02)  
        accel_y = 0.1 * math.cos(t) + random.gauss(0, 0.02)  
        accel_z = 1.0 + random.gauss(0, 0.02)  

        # Simulated gyroscope readings (degrees/second)  
        gyro_x = 10 * math.sin(t) + random.gauss(0, 0.5)  
        gyro_y = 8 * math.cos(t) + random.gauss(0, 0.5)  
        gyro_z = 5 * math.sin(2 * t) + random.gauss(0, 0.5)  

        writer.writerow([  
            round(t, 3),  
            round(accel_x, 3),  
            round(accel_y, 3),  
            round(accel_z, 3),  
            round(gyro_x, 3),  
            round(gyro_y, 3),  
            round(gyro_z, 3)  
        ])  

        # Display one reading every second  
        if i % SAMPLE_RATE == 0:  
            print(f"\nTime: {t:.2f} seconds")  
            print(f"Accelerometer: X={accel_x:.3f}, Y={accel_y:.3f}, Z={accel_z:.3f}")  
            print(f"Gyroscope: X={gyro_x:.3f}, Y={gyro_y:.3f}, Z={gyro_z:.3f}")  

print("\nIMU simulation completed")
print("Total readings:", TOTAL_SAMPLES)  
print("Data saved to imu_readings.csv")  

5. Save it, Ctrl+o, enter, ctrl+x  
6. python sensor_simulation.py  
7. head imu_readings.csv  

## 2. Implement a basic sensor filtering algorithm in Python  

1. Navigate to cd ~/week3_day6  
2. Create a new file nano sensor_filter.py  
3. 
import csv  
ALPHA = 0.2  
#Initialize previous filtered values  
filtered_values = {  
    "Accel_X": 0,  
    "Accel_Y": 0,  
    "Accel_Z": 0,  
    "Gyro_X": 0,  
    "Gyro_Y": 0,  
    "Gyro_Z": 0  
}  
#Low-pass filter function  
def low_pass_filter(raw_value, previous_value):  
    return ALPHA * raw_value + (1 - ALPHA) * previous_value  
#Read raw sensor dataset  
with open("imu_readings.csv", "r") as input_file:  
    reader = csv.DictReader(input_file)  
    with open("filtered_imu_readings.csv", "w", newline="") as output_file:  
        fieldnames = [  
            "Time",  
            "Accel_X",  
            "Accel_Y",  
            "Accel_Z",  
            "Gyro_X",  
            "Gyro_Y",  
            "Gyro_Z"  
        ]  

        writer = csv.DictWriter(output_file, fieldnames=fieldnames)  
        writer.writeheader()  

        for row in reader:  

            filtered_row = {"Time": row["Time"]}  

            for sensor in filtered_values:  

                raw_value = float(row[sensor])  

                filtered_value = low_pass_filter(  
                    raw_value,  
                    filtered_values[sensor]  
                )

                filtered_values[sensor] = filtered_value  

                filtered_row[sensor] = round(filtered_value, 4)  

            writer.writerow(filtered_row)  

print("Sensor filtering completed")  
print("Filtered dataset saved to filtered_imu_readings.csv")  

4. python sensor_filter.py  
5. Sensor filtering completed  
Filtered dataset saved to filtered_imu_readings.csv  
6. head filtered_imu_readings.csv  
7. Compare them against the original dataset: head imu_readings.csv  