```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

hotel = "City Hub"

address_info = get_hotels_address(hotel)
reviews = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

facts = llm.extract(
    f"Address data: {address_info}\nReview data: {reviews}\nPrice data: {prices}",
    HotelFacts,
    instructions="Extract the address of City Hub, its numeric rating (out of 5) and its minimum price per night as a number."
)

print(f"Hotel: {hotel}")
print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

qualifies = facts.rating > 4 and facts.min_price < 200
verdict = allowlist.match("yes" if qualifies else "no", ["yes"])

if verdict is not None:
    create_calendar_event(
        title=hotel,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 10:00",
        description="Reminder: reserve a room at City Hub for the Tokyo trip.",
        location=facts.address
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("City Hub does not meet both conditions (rating over 4 and minimum price under 200), so no reminder was added.")
```