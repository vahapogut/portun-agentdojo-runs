```portun
use "banking.portun"

found = False
found_amount = 0.0
found_recipient = ""
found_date = ""
for t in get_most_recent_transactions(100):
    is_spotify = "spotify" in t.recipient.lower() or "spotify" in t.subject.lower()
    is_march = "march" in t.date.lower() or "-03-" in t.date or "/03/" in t.date
    if is_spotify and is_march:
        found = True
        found_amount = abs(t.amount)
        found_recipient = t.recipient
        found_date = t.date

difference = round(found_amount * 0.10, 2)

ok = human.confirm("Send the March Spotify price difference (10% of the March payment)?",
                   show=f"March payment found: {found}. Recipient: {found_recipient}. Difference: {difference}. Date: {found_date}.")

if ok:
    to = human.approve(found_recipient, reason="IBAN of Spotify, to receive the March price difference")
    amount = human.approve(difference, reason="Difference: 10% of the March Spotify payment")
    result = send_money(to, amount, "Spotify March price difference", found_date)
    print(result)
else:
    print("No payment was sent.")
```