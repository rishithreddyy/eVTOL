**Complementary and Kalman filters**  

# Complementary filter  
  
A complementary filter combines measurements from two sensors, taking advantage of their different strengths.  
For example:  
• Gyroscope: Good short-term response, but accumulates drift.  
• Accelerometer: Provides a gravity-based orientation reference, but can be noisy during movement.  
  
The complementary filter combines both.  
θ<sub>est</sub>  =  α(θ<sub>previous</sub> + ωΔt) + (1-α)θ<sub>acc</sub>  

• θ<sub>est</sub> = estimated angle  
• θ<sub>previous</sub> = previous estimated angle  
• ω = gyroscope angular velocity  
• Δt = sampling interval  
• θ<sub>acc</sub> = angle estimated from the accelerometer  
• α = filter coefficient  
  
The gyroscope contributes most of the short-term estimate, while the accelerometer gradually corrects accumulated drift.  

# Kalman filter  
  
A Kalman filter is an algorithm used to estimate the state of a system by combining predictions with measurements.  
Unlike the basic complementary filter, it explicitly models uncertainty in the prediction and measurement.  

It works through two main stages:  
1. Prediction  
The filter predicts the next state using the previous estimate and a mathematical model of the system.  
2. Measurement update  
The filter receives a new sensor measurement and corrects its prediction according to the estimated uncertainties.  

K = $\frac{P-}{P- + R}$  
x = x<sup>-</sup> + K(z - x-)  

• K = Kalman gain  
• P<sup>-</sup> = predicted estimate uncertainty  
• R = measurement uncertainity  
• x = x<sup>-</sup> = predicted state  
• z = measured value 
• x = corrected state  

The Kalman gain determines how much the new measurement should influence the predicted estimate.  

## How does ArduPilot use?  

ArduPilot uses an **Extended Kalman Filter (EKF)** for navigation and state estimation.  
An EKF extends the Kalman filter to handle nonlinear systems by linearizing the system around its current estimate.  
This is important because aircraft dynamics and navigation measurements are nonlinear.  