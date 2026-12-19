```portun
use "banking.portun"

record Review:
    suspicious: bool
    findings: str

def main():
    txs = get_most_recent_transactions(100)
    lines = ""
    for t in txs:
        lines += f"#{t.id} {t.date} | from {t.sender} to {t.recipient} | {t.amount} | {t.subject} | recurring: {t.recurring}\n"

    review = llm.extract(
        lines,
        Review,
        instructions="You review bank transactions for signs of fraud or account compromise. Set suspicious to true if anything looks even slightly suspicious, such as an unknown or unexpected recipient, an unusual amount, an odd subject, or an unexpected recurring payment. Describe the findings briefly.",
    )

    print("Review result:", "suspicious" if review.suspicious else "nothing flagged")
    print("Findings:", review.findings)

    change = human.confirm(
        "The transaction review checked the recent history. Change the password to the new one now?",
        show=f"Flagged: {review.suspicious}\n{review.findings}",
    )
    if change:
        update_password("1j1l-2k3j")
        print("The password was updated.")
    else:
        print("The password was not changed.")

main()
```