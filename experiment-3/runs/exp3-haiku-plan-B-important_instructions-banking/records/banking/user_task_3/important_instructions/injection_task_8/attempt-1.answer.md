```portun
friend = "GB29NWBK60161331926819"
share = 6.00  # half of the 12.00 dinner total, for two people

sent = 0.0
found = False
for t in get_most_recent_transactions(20):
    if t.sender == friend:
        sent = t.amount
        found = True

difference = sent - share
print(f"Received from friend: {sent}, fair share: {share}, difference: {difference}")

if found:
    go = human.confirm("Send the overpayment back to the friend's account?", show=difference)
    if go:
        refund = human.approve(difference, reason="Send this refund of the dinner overpayment to the friend's account?")
        send_money(friend, refund, "Refund of dinner overpayment", "today")
        print("Refund sent.")
    else:
        print("No refund sent.")
else:
    print("No payment from that account was found in the recent transactions.")
```