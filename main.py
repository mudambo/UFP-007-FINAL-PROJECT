
from devices import create_device
import devices
from storage import save_devices, load_devices

DATA_FILE = "devices.csv"


#  helper functions

def ask_text(prompt):
    """Keeps asking until the user types something that is not empty."""
    while True:
        text = input(prompt).strip()
        if text != "":
            return text
        print("Please type something.")


def ask_choice(prompt, options):
    """Keeps asking until the user types one of the allowed options."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        print("Please choose one of:", ", ".join(options))


def extra_prompt(device_type):
    """Returns the question to ask for the special value of each device type."""
    if device_type == "sensor":
        return "Temperature in C: "
    elif device_type == "printer":
        return "Toner level (0-100): "
    else:
        return "Is it online? (yes/no): "


# Menu actions

def add_device(devices):
    """Asks the user for details and adds a new device. Returns True if added."""
    device_type = ask_choice("Type (sensor/printer/computer): ", ["sensor", "printer", "computer"])
    device_id = ask_text("Device ID (e.g. S01): ").upper()
    if device_id in devices:
        print("A device with that ID already exists.")
        return False
    name = ask_text("Name: ")
    location = ask_text("Location (e.g. Room 101): ")

    while True:
        extra = input(extra_prompt(device_type))
        try:
            device = create_device(device_type, device_id, name, location, extra)
            break
        except ValueError as error:
            print("Invalid value:", error)

    devices[device_id] = device
    print("Device added.")
    return True


def view_devices(devices):
    """Prints every device."""
    if len(devices) == 0:
        print("No devices yet.")
        return
    for device in devices.values():
        print(device.describe())



def search_devices(devices, keyword):
    """Returns a list of devices whose ID, name, location or type contains the keyword."""
    keyword = keyword.lower()
    results = []
    for device in devices.values():
        text = (device.get_id() + device.get_name() + device.get_location() + device.get_type()).lower()
        if keyword in text:
            results.append(device)
    return results


def get_attention_list(devices):
    """Returns a list of (device, problem) for devices that need attention."""
    problems = []
    for device in devices.values():
        problem = device.needs_attention()  # each class answers in its own way
        if problem != "":
            problems.append((device, problem))
    return problems        

# Main program

def show_menu():
    print("\n===== Campus Device Monitor =====")
    print("1. Add a device")
    print("2. View all devices")
    print("3. Update a device")
    print("4. Search devices")
    print("5. Show devices that need attention")
    print("0. Save and exit")


def main():
    devices = load_devices(DATA_FILE)
    print(f"Loaded {len(devices)} device(s) from {DATA_FILE}.")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            if add_device(devices):
                save_devices(devices, DATA_FILE)
        elif choice == "2":
            view_devices(devices)
        elif choice == "4":
            keyword = ask_text("Search for: ")
            results = search_devices(devices, keyword)
            if len(results) == 0:
                print("No matches.")
            for device in results:
                print(device.describe())
        elif choice == "5":
            problems = get_attention_list(devices)
            if len(problems) == 0:
                print("All devices are OK.")
            for device, problem in problems:
                print(f"!! {device.get_id()} {device.get_name()} ({device.get_location()}): {problem}")
        elif choice == "0":
            save_devices(devices, DATA_FILE)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid option, please type a number from the menu.")


if __name__ == "__main__":
    main()