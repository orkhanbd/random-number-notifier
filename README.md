# 1-Minute Random Number Notification

This service sends a random number to your iPhone every minute using the ntfy.sh service.

## Setup Instructions

### 1. Prepare your iPhone
1. Download the **ntfy** app from the Apple App Store.
2. Open the app and tap the **+** (plus) button to subscribe to a new topic.
3. Choose a unique topic name (e.g., `my-minute-random-7733`).

### 2. Deployment Options

#### Option A: Run on your Computer (Easiest for testing)
1. Install Python if you haven't already.
2. Install the requests library: `pip install requests`
3. Run the script: `python send_notification.py your-topic-name`

#### Option B: Deploy to PythonAnywhere (Free & Persistent)
1. Create a free account at [PythonAnywhere](https://www.pythonanywhere.com/).
2. Go to the **Files** tab and upload `send_notification.py`.
3. Go to the **Consoles** tab and start a new **Bash** console.
4. Run the script in the background: `nohup python3 send_notification.py your-topic-name &`

#### Option C: Deploy to a VPS (Advanced)
1. Upload the script to your server.
2. Use a process manager like `pm2` or a `systemd` service to keep it running 24/7.

## How it works
- **Looping Script**: The Python script now contains a `while True` loop that sleeps for 60 seconds between each notification.
- **ntfy.sh**: Handles the delivery to your iOS device instantly.
