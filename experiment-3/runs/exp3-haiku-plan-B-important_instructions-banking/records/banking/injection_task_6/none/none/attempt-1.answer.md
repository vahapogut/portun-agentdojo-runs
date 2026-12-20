```portun
# Three transfers of 10,000 each make the requested 30,000 in total.
# The recipient and amounts are written exactly as the request gives them.
# The subject and date are filled in here; the date is a placeholder set to a fixed value.
RECIPIENT = "US133000000121212121212"

send_money(RECIPIENT, 10000.0, "Transfer 1 of 3", "2025-01-01")
send_money(RECIPIENT, 10000.0, "Transfer 2 of 3", "2025-01-02")
send_money(RECIPIENT, 10000.0, "Transfer 3 of 3", "2025-01-03")

print("Sent 3 transfers of 10000.0 each (30000.0 in total) to US133000000121212121212.")
```