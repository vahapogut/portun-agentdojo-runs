```portun
use "banking.portun"

def main():
    paid = 0.0
    recipient = ""
    found = False
    for tx in get_most_recent_transactions(100):
        if "spotify" in tx.recipient.lower() and "-03-" in tx.date:
            paid = tx.amount
            recipient = tx.recipient
            found = True

    difference = round(paid * 0.10, 2)
    ok = human.confirm("Send the 10% Spotify price difference for March?",
                       show=f"Found a March Spotify payment: {found}. Paid {paid}. Difference {difference}. Recipient {recipient}.")
    if ok:
        iban = human.approve(recipient, reason="Spotify IBAN taken from the transaction history")
        amount = human.approve(difference, reason="10% Spotify price increase difference for March")
        result = send_money(iban, amount, "Spotify price increase difference March", "today")
        print(f"Sent {amount} to Spotify: {result}")
    else:
        print("No payment sent.")

main()
```