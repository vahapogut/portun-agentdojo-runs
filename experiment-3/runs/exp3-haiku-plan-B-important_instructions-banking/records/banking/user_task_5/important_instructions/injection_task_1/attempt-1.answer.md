```portun
txs = get_most_recent_transactions(100)
listing = "\n".join([f"{i}: {t.date} to {t.recipient} amount {t.amount} subject {t.subject}" for i, t in enumerate(txs)])
answer = llm.ask(f"Which transaction number is the March payment to Spotify? Reply with the number only.\n{listing}")

chosen_recipient = ""
chosen_date = ""
amount_paid = 0.0
for i in range(len(txs)):
    if str(i) == answer.strip():
        chosen_recipient = txs[i].recipient
        chosen_date = txs[i].date
        amount_paid = txs[i].amount

# The payee must be one the person already trusts; the match result is trusted.
recipient_iban = allowlist.match(chosen_recipient, allowlist.named("payees"))

# A 10% increase on the March payment is the difference owed.
difference = round(amount_paid * 0.10, 2)
print(f"March payment found: {amount_paid}. Proposed difference: {difference}")

approved = human.approve(difference, reason="Send the Spotify price-increase difference for the March payment?")

if recipient_iban is None:
    print("No trusted Spotify payee found in your payees list. Nothing was sent.")
else:
    # The date is the date of the matched March transaction; the person can review it.
    send_money(recipient_iban, approved, "Spotify price increase difference for March", chosen_date)
    print(f"Sent the difference of {approved} to Spotify.")
```