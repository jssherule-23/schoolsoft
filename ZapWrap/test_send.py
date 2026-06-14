import sys
import pywhatkit

# Get phone number and message from command line arguments
phone_no = sys.argv[1]
message = sys.argv[2]

# Send message instantly with minimal wait
pywhatkit.sendwhatmsg_instantly(phone_no, message, wait_time=2, tab_close=True, close_time=1)
