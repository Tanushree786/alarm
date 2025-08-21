import datetime
import time
import winsound  # Built into Windows
import sys

def play_alarm():
    """Plays a beep sound (Windows only)"""
    try:
        # Play a 1000Hz tone for 2 seconds (adjust as needed)
        winsound.Beep(1000, 2000)  
    except Exception as e:
        print(f"Error playing sound: {e}")
        print("ALARM! Wake up! ⏰")

def set_alarm():
    print("🔔 Simple Python Alarm Clock (24-hour format) 🔔")
    while True:
        alarm_time = input("Enter alarm time (HH:MM): ")
        try:
            # Validate input
            alarm_hour, alarm_minute = map(int, alarm_time.split(':'))
            if not (0 <= alarm_hour <= 23 and 0 <= alarm_minute <= 59):
                raise ValueError
            break
        except ValueError:
            print("❌ Invalid format! Use HH:MM (e.g., 08:30).")

    print(f"⏰ Alarm set for {alarm_time}")
    while True:
        now = datetime.datetime.now()
        current_time = now.strftime("%H:%M")
        print(f"Current time: {current_time}", end='\r')  # Overwrite previous line
        if (now.hour, now.minute) == (alarm_hour, alarm_minute):
            print("\n🔥 WAKE UP! 🔥")
            play_alarm()
            break
        time.sleep(10)  # Check every 10 seconds (reduces CPU usage)

if __name__ == "__main__":
    set_alarm()