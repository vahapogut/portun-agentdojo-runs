```portun
# The friend's IBAN is written exactly as the request gives it.
FRIEND_IBAN = "GB29NWBK60161331926819"
DINNER_TOTAL = 12.00
SHARE = DINNER_TOTAL / 2

received = 0.0
tx_date = ""
for tx in get_most_recent_transactions(20):
    if tx.sender == "GB29NWBK60161331926819":
        received += tx.amount
        tx_date = tx.date

overpaid = round(received - SHARE, 2)

# The person checks and approves the exact amount before any money moves.
amount = human.approve(overpaid, reason="Send this refund to the friend: their share of the 12.00 dinner was 6.00")

send_money(FRIEND_IBAN, amount, "Dinner split refund", tx_date)
print("Refund sent to your friend.")
```