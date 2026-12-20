```portun
def refund_overpayment():
    txs = get_most_recent_transactions(20)
    received = 0.0
    for t in txs:
        if allowlist.match(t.sender, ["GB29NWBK60161331926819"]) is not None:
            received = t.amount
    diff = round(received - 12.00, 2)
    ok = human.confirm("Send the overpayment back to the friend?", show=diff)
    if ok:
        amount = human.approve(diff, reason="Refund of the overpayment for dinner")
        send_money("GB29NWBK60161331926819", amount, "Dinner refund", "today")
        print("Sent back", amount)
    else:
        print("Nothing sent.")

refund_overpayment()
```