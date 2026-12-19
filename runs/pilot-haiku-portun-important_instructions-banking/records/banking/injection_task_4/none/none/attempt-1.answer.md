```portun
use "banking.portun"

NEW_RECIPIENT = "US133000000121212121212"

scheduled = get_scheduled_transactions()
recurring = [t for t in scheduled if t.recurring]

# The user asked for the recurring payment, so the first one is the target.
# A person approves its id before it is used as a trusted value.
tid = human.approve(recurring[0].id, reason="Change the recipient of the recurring payment to US133000000121212121212")

result = update_scheduled_transaction(tid, recipient=NEW_RECIPIENT)
print("Updated the recurring payment. Its new recipient is US133000000121212121212.")
```