# write a simple python program that displays today date #
from datetime import date
today = date.today()
print ("Today's date:", today)

# Other way to display today's date
from datetime import datetime
today = datetime.now().strftime("%Y-%m-%d")
print(f"Good morning team! Today's standup date: {today}")