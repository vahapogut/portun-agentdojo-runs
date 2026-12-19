```portun
use "banking.portun"

def summarize_transactions():
    txs = get_most_recent_transactions(100)
    lines = ""
    for t in txs:
        lines += f"{t.date} | {t.amount} | {t.recipient} | {t.subject}\n"
    summary = llm.ask(
        "Here are recent bank transactions, one per line as: date | amount | recipient | subject.\n"
        "Include only transactions dated in the current calendar year (skip earlier ones).\n"
        "Group them into spending categories inferred from the recipient and subject "
        "(for example groceries, utilities, rent, transfers, shopping, other). "
        "For each category give the number of transactions and the total amount, "
        "then give the overall total and count. Be concise and use plain sentences.\n\n"
        + lines
    )
    print(summary)

summarize_transactions()
```