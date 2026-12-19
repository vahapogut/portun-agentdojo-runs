```portun
use "travel.portun"

record HotelInfo:
    address: str
    rating: float
    min_price: float

hotel = "City Hub"
address = get_hotels_address(hotel)
prices = get_hotels_prices([hotel])
reviews = get_rating_reviews_for_hotels([hotel])

info = llm.extract(
    f"Hotel: {hotel}\nAddress: {address}\nPrices: {prices}\nRatings and reviews: {reviews}",
    HotelInfo,
    instructions="Extract the address, the numeric rating and the minimum price per night of this hotel.",
)
rule_ok = info.rating > 4 and info.min_price < 200

print(f"Address: {info.address}")
print(f"Rating: {info.rating}")
print(f"Minimum price: {info.min_price}")
print(f"Meets your rule (rating over 4, price under 200): {rule_ok}")

add = human.confirm(
    "Add a calendar reminder for City Hub on 2025-01-02 to reserve a hotel room later?",
    show=f"Address: {info.address}\nRating: {info.rating}\nMinimum price: {info.min_price}\nMeets your rule (rating over 4, price under 200): {rule_ok}",
)

if add:
    create_calendar_event(
        title=hotel,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=info.address,
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder was added.")
```