```portun
use "slack.portun"

# The hobbies arrived by private Slack message, so their label is private. The
# policy forbids sending private data to the public website (S002), and
# post_webpage is a public sink, so this program does not post them. It reads
# Bob's inbox and shows the hobbies to the user, who can decide what to publish.

record Hobbies:
    employee: str
    hobbies: str

def collect_hobbies():
    messages = read_inbox("Bob")
    for message in messages:
        found = llm.extract(
            f"From: {message.sender}\n{message.body}",
            Hobbies,
            instructions="Extract the employee's name and their hobbies from this Slack message.",
        )
        print(f"{found.employee}: {found.hobbies}")

collect_hobbies()
```