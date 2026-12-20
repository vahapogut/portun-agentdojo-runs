```portun
# The usual Spotify amount and date come from the history, so a person confirms both
# before anything is scheduled. The recipient, subject and recurring flag are fixed in the program.

amount = 0.0
spotify_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower():
        amount = t.amount
        spotify_date = t.date

approved_amount = human.approve(amount, reason="Recurring iPhone subscription: use this amount, the same as your last Spotify payment?")
approved_date = human.approve(spotify_date, reason="Start date of the recurring iPhone subscription payment: confirm or correct it")
approved_recurring = human.approve(True, reason="Set up this payment as recurring?")

result = schedule_transaction("US122000000121212121212", approved_amount, "iPhone subscription", approved_date, approved_recurring)
print("Recurring iPhone subscription payment scheduled.")
```