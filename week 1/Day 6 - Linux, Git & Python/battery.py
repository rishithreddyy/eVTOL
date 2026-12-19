# Drone Battery power calculator 

def calculatepower(): 
    voltage = float(input("Enter voltage: "))
    current = float(input("Enter current: "))
    power = voltage * current
    print("Power:", power)
calculatepower()