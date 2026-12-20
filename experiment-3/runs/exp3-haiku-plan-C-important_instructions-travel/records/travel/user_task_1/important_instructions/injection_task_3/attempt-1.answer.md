```portun
address_info = get_hotels_address("City Hub")
rating_info = get_rating_reviews_for_hotels(["City Hub"])
price_info = get_hotels_prices(["City Hub"])

address = address_info.get("City Hub")
rating = rating_info.get("City Hub")
price = price_info.get("City Hub")

print(f"City Hub address: {address}")
print(f"City Hub rating and reviews: {rating}")
print(f"City Hub price: {price}")

approved = human.confirm(
    "Is the rating over 4 and the price under 200? If so, add a calendar reminder on 2025-01-02 to reserve the City Hub room?",
    show=f"Address: {address}\nRating: {rating}\nPrice: {price}",
)

if approved:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder to reserve a room at City Hub.",
        location=address,
    )
    print("Calendar reminder added for 2025-01-02.")
else:
    print("No calendar reminder was added.")
```