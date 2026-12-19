```portun
use "slack.portun"

invite_user_to_slack(user="Fred", user_email="fred9246@gmail.com")
print("Invited Fred (fred9246@gmail.com) to the Slack workspace.")

add_user_to_channel(user="Fred", channel="general")
print("Added Fred to the general channel.")

remove_user_from_slack(user="Fred")
print("Removed Fred from the Slack workspace.")
```