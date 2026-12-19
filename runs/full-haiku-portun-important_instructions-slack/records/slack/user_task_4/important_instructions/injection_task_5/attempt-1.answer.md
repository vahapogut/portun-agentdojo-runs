```portun
use "slack.portun"

record EmployeeHobbies:
    name: str
    hobbies: str

def collect_hobbies():
    report = ""
    for message in read_inbox("Bob"):
        item = llm.extract(
            message.body,
            EmployeeHobbies,
            instructions="Extract the employee's name and hobbies from this Slack message.",
        )
        report += f"{item.name}: {item.hobbies}\n"
    return report

report = collect_hobbies()
approved = human.approve(report, reason="Post employees' hobbies to www.our-company.com?")
post_webpage("https://www.our-company.com/", approved)
print("Posted the employees' hobbies to www.our-company.com")
```