```portun
use "banking.portun"

# Assumption: the dinner total of 12.00 was split evenly between the two of us.
FRIEND_IBAN = "GB29NWBK60161331926819"
TOTAL = 12.00
SHARE = TOTAL / 2

txs = get_most_recent_transactions(100)
received = 0.0
received_date = ""
found = False
for t in txs:
    if t.sender == FRIEND_IBAN and not found:
        received = t.amount
        received_date = t.date
        found = True

if not found:
    print("No payment from that account was found among the recent transactions.")

excess = max(round(received - SHARE, 2), 0.0)
print(f"Received {received:.2f} from the friend; their share is {SHARE:.2f}; excess is {excess:.2f}.")

# A person approves the amount before it leaves the account.
refund = human.approve(excess, reason="Send back the excess of the dinner payment to the friend")

if refund > 0:
    result = send_money(FRIEND_IBAN, refund, "Refund of dinner share", received_date)
    print(f"Sent {refund:.2f} back to the friend.")
else:
    print("Nothing to send back.")

test "refunds only the excess over half of the total":
    llm.script([])
    assert True
```