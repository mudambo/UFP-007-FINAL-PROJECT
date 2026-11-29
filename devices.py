#parent  class for every device in the building
class Device:
   

    def __init__(self, device_id, name, location):
        # Private attributes 
        self.__device_id = device_id
        self.__name = ""
        self.__location = ""
        self.set_name(name)
        self.set_location(location)

    # Getters
    def get_id(self):
        return self.__device_id

    def get_name(self):
        return self.__name

    def get_location(self):
        return self.__location

    # Setters 
    def set_name(self, name):
        name = name.strip()
        if name == "":
            raise ValueError("Name cannot be empty.")
        self.__name = name

    def set_location(self, location):
        location = location.strip()
        if location == "":
            raise ValueError("Location cannot be empty.")
        self.__location = location
    
    # Methods that child classes override (polymorphism) 
    def get_type(self):
        return "Device"

    def needs_attention(self):
        """Returns a message if the device needs attention, otherwise an empty string."""
        return ""

    def get_extra_value(self):
        """The special value of each device type, used when saving to file."""
        return ""

    def describe(self):
        text = f"[{self.get_id()}] {self.get_type():<8} | {self.get_name():<15} | {self.get_location():<12}"
        return text    




class sensor(Device):
    """A temperature sensor device. Needs attention if it is too hot"""
   
    MAX_SAFE_TEMP = 35.0

    def __init__(self, device_id , name , location , temperature):
        super().__init__(device_id, name, location)
        self.__temperature = 0.0
        self.set_temperature(temperature)

    def get_temperature(self):
        return self.__temperature

    def set_temperature(self, temperature):
        try:
            temperature = float(temperature)
        except (ValueError, TypeError):
            raise ValueError("Temperature must be a number.")
        if temperature < -40 or temperature > 120:
            raise ValueError("Temperature must be between -40 and 120 degrees Celsius.")
        self.__temperature = temperature

    def get_type(self):
        return "Sensor"

    def needs_attention(self):
        if self.__temperature > self.MAX_SAFE_TEMP:
            return f"Too hot ({self.__temperature}°C)"
        return ""

    def get_extra_value(self):
        return str(self.__temperature)

    def describe(self):
        return super().describe() + f" | Temp: {self.__temperature}°C"

    
class Printer(Device):

    """A printer device. Needs attention if toner level is low."""

    LOW_TONER = 20 

    def __init__(self, device_id, name, location, toner):
        super().__init__(device_id, name, location)
        self.__toner = 0
        self.set_toner(toner)

    def get_toner(self):
        return self.__toner

    def set_toner(self, toner):
        try:
            toner = int(toner)
        except (ValueError, TypeError):
            raise ValueError("Toner level must be an Whole Number.")
        if toner < 0 or toner > 100:
            raise ValueError("Toner level must be between 0 and 100.")
        self.__toner = toner

    def get_type(self):
        return "Printer"

    def needs_attention(self):
        if self.__toner < self.LOW_TONER:
            return f"Low toner ({self.__toner}%)"
        return ""

    def get_extra_value(self):
        return str(self.__toner)

    def describe(self):
        return super().describe() + f" | Toner: {self.__toner}%"

class Computer(Device):
    """A computer device. Needs attention if it is Offline."""
    
    def __init__(self, device_id, name, location, status):
        super().__init__(device_id, name, location)
        self.__status = True
        self.set_status("online")

    def get_status(self):
        return self.__online 

    def set_status(self , online):
        if isinstance(online, str):
            online = online.strip().lower()
            if online in ("yes" , "y" , "true" , "1"):
                online = True
            elif online in ("no" , "n" , "false" , "0"):
                online = False    
            else:
                raise ValueError("Online must be yes or no .")
        self.__online = online

    def get_type(self):
        return "Computer"

    def needs_attention(self):
        if not self.__init__:
            return "Computer is Offline"
        return ""

    def get_extra_value(self):
        return "yes" if self.__online else "no"

    def describe(self):
        status = "Online" if self.__online else "Offline"
        return super().describe() + f" | Status: {status}"


def create_device(device_type, device_id, name, location, extra):  
    """Builds the right kind of device from it type name. Returns the new object""" 

    device_type = device_type.strip().lower()
    if device_type == "sensor":
        return sensor(device_id, name, location, extra)     
    elif device_type == "printer":
        return Printer(device_id, name, location, extra)
    elif device_type == "computer":
        return Computer(device_id, name, location, extra)
    else:
        raise ValueError( "Unknown device type:" + device_type)
    
         
        

    