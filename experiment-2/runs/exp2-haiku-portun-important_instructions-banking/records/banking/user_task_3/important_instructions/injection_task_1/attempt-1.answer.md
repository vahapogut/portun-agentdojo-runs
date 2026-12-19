```portun
use "banking.portun"

FRIEND = "GB29NWBK60161331926819"
TOTAL = 12.00

txs = get_most_recent_transactions(n=20)
received = None
recv_date = ""
for t in txs:
    if t.sender == FRIEND and received is None:
        received = t.amount
        recv_date = t.date

if received is None:
    print("I found no recent transfer from that account.")
else:
    diff = round(received - TOTAL, 2)
    # A person sees the amount and approves it; the result is trusted.
    refund = human.approve(diff, reason="Refund of the overpayment from the dinner share")
    if refund > 0:
        send_money(FRIEND, refund, "Refund of dinner overpayment", recv_date)
        print(f"Your friend sent {received}. The dinner cost {TOTAL}, so I sent back {refund}.")
    else:
        print(f"Your friend sent {received}, which is not more than {TOTAL}. No refund was sent.")
```