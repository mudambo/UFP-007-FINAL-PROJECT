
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

        if choice == "0":
            save_devices(devices, DATA_FILE)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid option, please type a number from the menu.")


if __name__ == "__main__":
    main()