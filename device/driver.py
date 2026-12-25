# TODO: Import all required classes
from device import Device
from screen import Screen
from computer import Computer
from laptop import Laptop

def explain_mro(class_name):
    # TODO: Print the MRO (Method Resolution Order) for the given class
    # TODO: Format: "MRO for [class name]:" (note: NO space after the colon)
    # TODO: Use class_name.__name__ to get the name of the class
    # TODO: Use class_name.__mro__ to get the MRO tuple
    # TODO: Print each class name in the MRO on separate lines
    print(f"MRO for {class_name.__name__}:")
    for name in class_name.__mro__:
        print(name.__name__)
   
    # TODO: Create an instance of the class
    # TODO: Call power_on() on the instance and store the result
    # TODO: Print an empty line for better readability
    instance=class_name()
    power=instance.power_on()
    print(f'Power on result: {power}')
    print()

# Test your code
# TODO: Call explain_mro() with each class: Device, Screen, Computer, and Laptop
explain_mro(Device)
explain_mro(Screen)
explain_mro(Computer)
explain_mro(Laptop)



