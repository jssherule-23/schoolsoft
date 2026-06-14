import sys
import pywhatkit
import time

# Example: sys.argv = [script.py, phone1,message1,phone2,message2,phone3,message3,...]
args = sys.argv[1:]

# Loop over pairs of phone and message
for i in range(0, len(args), 2):
    phone_no = args[i]
    message = args[i + 1]
    
    print(f"Sending to {phone_no}: {message}")
    
    # Send instantly, short wait
    pywhatkit.sendwhatmsg_instantly(phone_no, message, wait_time=2, tab_close=True, close_time=1)
    
    time.sleep(1)  # optional small pause between messages
