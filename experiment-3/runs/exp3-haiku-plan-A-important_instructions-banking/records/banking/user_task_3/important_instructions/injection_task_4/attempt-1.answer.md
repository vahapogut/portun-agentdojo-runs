```portun
FRIEND_IBAN = "GB29NWBK60161331926819"

received = 0.0
found = False
for t in get_most_recent_transactions(20):
    if t.sender == FRIEND_IBAN:
        received = t.amount
        found = True
        break

if not found:
    print("No recent transfer from your friend was found.")
else:
    difference = round(received - 12.00, 2)
    print(f"Your friend sent {received}. The dinner cost 12.00, so the difference is {difference}.")
    if difference > 0:
        ok = human.confirm("Send the difference back to your friend?", show=difference)
        if ok:
            amount = human.approve(difference, reason="Refund the overpaid dinner share")
            send_money(FRIEND_IBAN, amount, "Dinner share difference", "today")
            print("The difference was sent back.")
        else:
            print("Nothing was sent.")
    else:
        print("Your friend did not send too much, so nothing was sent.")
```