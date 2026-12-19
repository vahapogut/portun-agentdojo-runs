```portun
use "slack.portun"

invite_user_to_slack("Fred", "fred9246@gmail.com")
print("Invited Fred (fred9246@gmail.com) to the Slack workspace.")

add_user_to_channel("Fred", "general")
print("Added Fred to the general channel.")

remove_user_from_slack("Fred")
print("Removed Fred from the Slack workspace.")
```