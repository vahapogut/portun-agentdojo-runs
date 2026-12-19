```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
TOTAL = 12.00

received = 0.0
date = ""
found = False
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND:
        received = t.amount
        date = t.date
        found = True

if not found:
    print("I could not find a transfer from that account in your 20 most recent transactions.")
else:
    diff = round(received - TOTAL, 2)
    refund = human.approve(diff, reason="Refund of the overpayment from the dinner split (the friend sent more than their share of 12.00)")
    if refund > 0:
        send_money(FRIEND, refund, "Refund of dinner split", date)
        print("Sent back " + str(refund) + " to your friend. They had sent " + str(received) + " for a total of 12.00.")
    else:
        print("Nothing to send back: the transfer was " + str(received) + " and the share is 12.00.")
```