**Basic Electronics and Power Systems**  

# Voltage, Current, Resistance and Power  

## 1. Voltage (V)  

<img src="image.png" width="250">  

The electrical potential difference between two points. It is the electrical pressure that drives current through a circuit.  
Unit: volts (V)  
**V = I x R**  

## 2. Current (I)  

<img src="image-1.png" width="250">  

The rate at which electric charge flows through a circuit.  
Unit: ampere (A)  
I = $\frac{V}{R}$  

## 3. Resistance (R)  

<img src="image-2.png" width="250">  

The opposition a component or a material offers to the flow of current.  
Unit: ohms (Ω)  
R = $\frac{V}{I}$

## 4. Power (P)  

Electrical Power tells how quickly enery is being transferred or consumed.  
unit: watts (W)

**P = V x I**  
**P = I<sup>2</sup> x R**  

# Ohm's Law  

Ohm's law states that the electric current flowing through a conductor between two points is directly proportional to the voltage across the two points and inversely proportional to the resistance between them, provided physical conditions like temperature remain constant.  
**V = I * R**  

# Series and Parallel  

<img src="image-3.png" width="300">   

## 1. Series connection  

Components are connected one after another in a single path.  
• Current is the same through every component  
• Voltage is divided across the components  
• Total resistance is the sum of individual resistances  
**R<sub>T</sub> = R<sub>1</sub> + R<sub>2</sub> + ...** 

## 2. Parallel connection  
Components are connected one after another in a single path.  
• Voltage is the same through every branch  
• Current divides between the branches    
• Total resistance is the sum of individual resistances  
**$\frac{1}{R}$ = $\frac{1}{R1}$ + $\frac{1}{R2}$ + ...** 

### Application to an eVTOL  

Battery cells can be arranged in series and parallel to obtain the required voltage and capacity.  
A series connection increases voltage, whaereas a parallel connection increases capacity and, when properly designed, current capability.  

# LiPo Batteries and Cell configurations  

<img src="image-4.png" width="350">  

A Lithium Polymer (LiPo) battery is commonly used in drones because it offers high energy density and can supply relatively high current.  
A LiPo battery consists of individual cells connected together.  
Each LiPo cell has:  
|Parameter|Voltage|  
|-|-|  
|Nominal voltage | 3.7 V|  
|Fully charged voltage |4.2 V|  
|Typical storage voltage| ~3.8-3.85 V|  

## What do 3S and 4S mean?    

The letter S memans cells are connected in series.  
**V<sub>nominal</sub> = 3.7 x S**  
**V<sub>full</full> = 4.2 x S**  

**3S LiPo**  
3 cells in series  
V<sub>nominal</sub> = 3.7 x 3 = 11.1 V  
V<sub>full</full> = 4.2 x 3 = 12.6 V  

**4S LiPo**  
4 cells in series  
V<sub>nominal</sub> = 3.7 x 4 = 14.8 V  
V<sub>full</full> = 4.2 x 4 = 16.8 V  

## Why use a 4S battery intead of a 3S battery?    

For the same electrical power, a higher voltage generally means a lower current.  
**P = V x I**

So, the 4S system draws less current for the same power. This can reduce resistive losses in wiring, provided the ESC, motor, and other components are rated for the higher voltage.  

## Battery Capacity  

Battery capacity describes how much electrical charge a battery can store.  
It is commonly specified in:  
**mAh: milliampere-hours**  
**Ah: ampere-hours**  

*NOTE: Capacity is not the same as voltage. A 2200 mAh battery and a 5000 mAh battery could both be 4S batteries. They have the same nominal voltage, but different capacities.*  

### C-rating: maximum discharge capacity  

The C-rating indicates how quickly a battery can theoretically discharge relative to its capacity.  

The theoretical maxium continuous current is:  
**I<sub>max</max> = C-rating x Capacity(Ah)**  

# LiPo charging, storage and handling safety  

LiPo batteries require careful handling. Incorrect charging, physical damage, short circuits or excessive discharge can cause overheating, fire or battery failure.  

## Precautions  

**1. Use a compatible balance charger:** Select thr correct LiPo cell count and charging setting.  
**2. Never overchange:** A standard LiPo cell msut not exceed 4.2 V.  
**3. Monitor charging:** Never leave a battery charging unattended.  
**4. Use a fire resistant charging location:** Keep the battery away from combustible materials.  
**5. Inspect before use:** Do not use swollen, punctured, leaking or physically damaged batteries.  
**6. Avoid short circuits:** Prevent exposed battery terminals from touching conductive objects.  
**7. Avoid excessive discharge:** Follow the manufacturer's minimum cell-voltage limits and use appropriate low-voltage warnings.  
**8. Store correctly:** Use the manufacturer's recommended storage voltage, in a cool, dry, dire-safe location.  
**9. Allow cooling:** Let the battery cool after heavy use before charging it again.  
**10. Never charge a damaged battery:** Isolate it safely and follow appropriate local battery disposal procedures.  

## 5 basic electrical problems  

1. A 12 V supply is connected to a 4 Ω resistor. Find the current.  

   I = $\frac{V}{R}$ = $\frac{12}{4}$ = 3 A  

2. A component draws 2 A from a 24 V supply. Find its resistance.  

   R = $\frac{V}{I}$ = $\frac{24}{2}$ =  12 Ω  

3. An ESC draws 15 A from a 14.8 V battery. Find its electrical input power.

   P = V x I = 14.8 x 15 = 222 W  

4. Two 10 Ω resistors are connected: 

   In series: R<sub>T</sub> = 10 + 10 = 20 Ω  
   In parallel: R<sub>T</sub> = $\frac{10 * 10}{10 + 10}$ = 5 Ω  

5. A 5000 mAh battery has a 30C discharge rating. Find its theoretical maximum continuous current. 

   5000mAh = 5 Ah  
   I<sub>max</max> = C-rating x Capacity(Ah) = 30 x 5 = 150 A  

# Supporting topic: Theoretical versus usable battery current  

Suppose  eVTOL uses a 4S, 5000 mAh, 30C battery.  
|Parameter|Value|  
|-|-|  
|Nominal voltage | 3.7 V|  
|Fully charged voltage |4.2 V|  
|Capacity|5Ah|  
|C-rating|30C|  
|Theoretical maximum current| 150 A|  
|Theoretical electrical power| 2220 W|  

*However, this does not mean the aircraft can safely use 2220 W continuously. Actual performance depends on battery condition, temperature, voltage sag, manufacturer specifications and the ratings of the connected components.*