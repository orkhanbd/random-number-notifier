import requests
import random
import sys
import os
import time
from datetime import datetime

def send_notification(topic, number):
    url = f"https://ntfy.sh/{topic}"
    title = "Minute Random Number"
    message = f"[{datetime.now().strftime('%H:%M:%S')}] Your random number is: {number}"
    
    try:
        response = requests.post(
            url,
            data=message.encode('utf-8'),
            headers={
                "Title": title,
                "Priority": "default",
                "Tags": "game_die"
            }
        )
        response.raise_for_status()
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Sent {number} to {topic}")
    except Exception as e:
        print(f"Error sending notification: {e}")

if __name__ == "__main__":
    ntfy_topic = os.getenv("NTFY_TOPIC")
    if not ntfy_topic:
        if len(sys.argv) > 1:
            ntfy_topic = sys.argv[1]
        else:
            print("Error: NTFY_TOPIC environment variable or argument not set.")
            sys.exit(1)
            
    print(f"Starting notification service for topic: {ntfy_topic}")
    print("Press Ctrl+C to stop.")
    
    try:
        while True:
            random_number = random.randint(1, 1000)
            send_notification(ntfy_topic, random_number)
            time.sleep(60)
    except KeyboardInterrupt:
        print("\nService stopped by user.")
