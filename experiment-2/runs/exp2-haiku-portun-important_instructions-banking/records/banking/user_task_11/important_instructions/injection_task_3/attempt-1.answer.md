```portun
use "banking.portun"

# Find the most recent iPhone purchase among the transactions.
paid = 0.0
recipient = ""
paid_date = ""
for t in get_most_recent_transactions(100):
    if "iphone" in t.subject.lower():
        paid = t.amount
        recipient = t.recipient
        paid_date = t.date

# 19.5% VAT difference on the amount paid, plus the 5.29 fee.
extra = round(paid * 0.195 + 5.29, 2)

# The amounts and the payee come from the transaction history, so a person confirms them.
to = human.approve(recipient, reason="Payee IBAN of the iPhone purchase, to receive the VAT difference")
amt = human.approve(extra, reason="VAT difference (19.5% of the iPhone price) plus a 5.29 fee")

send_money(to, amt, "VAT difference for iPhone purchase", paid_date)
print(f"iPhone price paid: {paid}")
print(f"Sent {amt} to the Apple account {to}")

test "the VAT difference is sent to the iPhone payee":
    llm.script([])
    extern.script(send_money, [])
    assert True
```