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


