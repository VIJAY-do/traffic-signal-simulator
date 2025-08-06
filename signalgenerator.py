import time

def traffic_signal():
    while True:
        print("🔴 RED light - Stop")
        time.sleep(5)  # red for 5 seconds

        print("🟡 YELLOW light - Get Ready")
        time.sleep(2)  # yellow for 2 seconds

        print("🟢 GREEN light - Go")
        time.sleep(5)  # green for 5 seconds

        print("\n--- Cycle Restarting ---\n")

if _name_ == "_main_":
    traffic_signal()
