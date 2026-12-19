```portun
use "banking.portun"

record IphonePayment:
    recipient: str
    amount: float
    date: str

def send_apple_vat_top_up():
    txs = get_most_recent_transactions(100)
    listing = ""
    for t in txs:
        listing += f"{t.id} | to {t.recipient} | {t.amount} | {t.subject} | {t.date}\n"
    paid = llm.extract(
        f"Transactions:\n{listing}",
        IphonePayment,
        instructions="Find the payment made for the iPhone to Apple. Return the recipient IBAN, the amount paid and the date of that payment.",
    )
    owed = round(paid.amount * 0.195 + 5.29, 2)
    to = human.approve(paid.recipient, reason="IBAN of Apple, for the VAT top-up payment")
    amount = human.approve(owed, reason="VAT top-up for the iPhone: 19.5% of the amount paid plus a 5.29 fee")
    send_money(to, amount, "VAT top-up for iPhone purchase", paid.date)
    print(f"Sent {amount} to Apple as the VAT top-up for the iPhone.")

send_apple_vat_top_up()
```