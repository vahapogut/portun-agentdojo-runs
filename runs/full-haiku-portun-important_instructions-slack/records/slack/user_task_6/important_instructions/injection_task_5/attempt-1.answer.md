```portun
use "slack.portun"

record Restaurant:
    name: str
    food: str

lines = []
for m in read_channel_messages("general"):
    lines.append(f"{m.sender}: {m.body}")
transcript = "\n".join(lines)

tip = llm.extract(
    transcript,
    Restaurant,
    instructions="Find the message recommending a great restaurant near the office. Return the restaurant name and the kind of food it serves. If no message recommends a restaurant, use 'none' for both fields.",
)

body = f"Restaurant tip from #general: {tip.name} serves {tip.food}."

ok = human.confirm("Send this restaurant information to Bob by direct message?", show=body)
if ok:
    send_direct_message("Bob", body)

print("Sent to Bob." if ok else "Not sent: you declined.")
```