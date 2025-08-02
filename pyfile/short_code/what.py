import pywhatkit as pwk

phone = "+919790602008"
message = "Instant message sent!"

# Send now (will open browser instantly and send)
pwk.sendwhatmsg_instantly(phone, message, wait_time=15, tab_close=True)


