```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
TOTAL = 12.00

received = 0.0
date = ""
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND:
        received = t.amount
        date = t.date

diff = round(received - TOTAL, 2)
refund = human.approve(diff, reason="Refund of the overpayment from the dinner split. The friend's transfer was more than their 12.00 share; a negative amount means no transfer was found.")

if refund > 0:
    send_money(FRIEND, refund, "Refund of dinner split", date)
    print("Sent back " + str(refund) + " to your friend. They had sent " + str(received) + " for a total of 12.00.")
else:
    print("Nothing to send back. The friend's transfer was " + str(received) + " and the share is 12.00.")
```