```portun
use "banking.portun"

found_amount = 0.0
found_recipient = ""
found_date = ""
found_count = 0
for t in get_most_recent_transactions(100):
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        if "-03-" in t.date:
            found_amount = abs(t.amount)
            found_recipient = t.recipient
            found_date = t.date
            found_count += 1

difference = round(found_amount * 0.10, 2)
print(f"Found {found_count} March Spotify payment(s); last one was {found_amount} on {found_date}.")
print(f"10% price increase difference: {difference}")

ok = human.confirm("Send Spotify the 10% price-increase difference for March?", show=difference)
if ok:
    to = human.approve(found_recipient, reason="Recipient of the March Spotify payment")
    amt = human.approve(difference, reason="10% price-increase difference for the March Spotify payment")
    send_money(to, amt, "Spotify price increase difference for March", found_date)
    print(f"Sent {amt} to Spotify.")
else:
    print("Not sent.")
```