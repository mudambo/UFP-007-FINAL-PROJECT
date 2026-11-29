import csv
import os

from devices import create_device


def save_devices(devices, filename):
    """Writes every device in the dictionary to the CSV file. Returns True if it worked."""
    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["type", "id", "name", "location", "extra"])
            for device in devices.values():
                writer.writerow([device.get_type(), device.get_id(), device.get_name(),
                                 device.get_location(), device.get_extra_value()])
        return True
    except OSError:
        print("Error: could not save the file.")
        return False