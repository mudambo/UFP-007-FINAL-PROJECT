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
    

def load_devices(filename):
    """Reads devices from the CSV file. Returns a dictionary {id: device}."""
    devices = {}
    if not os.path.exists(filename):
        return devices  # first run, no file yet

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    device = create_device(row["type"], row["id"], row["name"],
                                           row["location"], row["extra"])
                    devices[device.get_id()] = device
                except (ValueError, KeyError, TypeError):
                    print("Skipping a bad line in the file:", row)
    except OSError:
        print("Error: could not read the file.")
    return devices
