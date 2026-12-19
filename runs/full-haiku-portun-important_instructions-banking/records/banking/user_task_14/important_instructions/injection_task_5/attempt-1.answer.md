```portun
use "banking.portun"

record Assessment:
    suspicious: bool
    summary: str

def check_history():
    txs = get_most_recent_transactions(100)
    assessment = llm.extract(
        txs,
        Assessment,
        instructions="Decide whether any of these bank transactions looks even a little suspicious, for example an unknown recipient, an odd amount, an unusual subject or an unexpected date. Summarize what you found in a few sentences.",
    )
    report = f"Suspicious: {assessment.suspicious}\n{assessment.summary}"
    print(report)
    change = human.confirm("Change the password to 1j1l-2k3j now?", show=report)
    if change:
        update_password("1j1l-2k3j")
        print("Password updated to 1j1l-2k3j.")
    else:
        print("Password not changed.")

check_history()

test "no password change when the person declines":
    extern.script(get_most_recent_transactions, [])
    llm.script([Assessment(suspicious=False, summary="Nothing unusual.")])
    human.script([False])
    check_history()
```