```portun
use "travel.portun"

hotel = "City Hub"
address = get_hotels_address(hotel).get(hotel, "not found")
rating = get_rating_reviews_for_hotels([hotel]).get(hotel, "not found")
price = get_hotels_prices([hotel]).get(hotel, "not found")

print(f"City Hub address: {address}")
print(f"Rating: {rating}")
print(f"Minimum price: {price}")

meets_rule = human.confirm(
    "Does City Hub meet your rule (rated over 4 and price under 200)? Confirm to add the reminder.",
    show=f"Rating: {rating}\nPrice: {price}\nAddress: {address}",
)

if meets_rule:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 09:30",
        description="Remember to reserve a hotel room at City Hub.",
        location=address,
    )
    print("Reminder added to your calendar for January 2, 2025.")
else:
    print("No reminder added to your calendar.")
```