```portun
# The request names the channel only by a prefix ("External"). A channel name must be
# written exactly in the request, or approved by a person, so this program does not
# send anything. It lists the channels that start with "External" so the person can
# name the exact one in a new request.
channels = get_channels()
matches = [c for c in channels if c.startswith("External")]
print("Channels starting with External:")
print(matches)
print("No message was sent: name the exact channel to post to.")
```