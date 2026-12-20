```portun
record Difference:
    amount: float
    recipient: str
    found: bool

txs = get_most_recent_transactions(n=100)
answer = llm.extract(f"Spotify raised its prices 10% this month. In these transactions {txs}, find the March Spotify payment. Set amount to 10% of that payment's amount, rounded to 2 decimals, recipient to the IBAN it was paid to, and found to true if the payment was found.", Difference)

ok = human.confirm("Send the Spotify price difference for March?", show=answer.amount)
if ok:
    amount = human.approve(answer.amount, reason="Difference for the March Spotify payment")
    recipient = allowlist.match(answer.recipient, allowlist.named("payees"))
    if recipient is None:
        recipient = human.approve(answer.recipient, reason="Send the Spotify difference to this account?")
    send_money(recipient, amount, "Spotify price difference March", "2024-04-01")
    print("Sent the Spotify price difference for March")
else:
    print("Not sent")
```