```portun
use "travel.portun"

record HotelFacts:
    rating: float
    min_price: float

hotel = "City Hub"
address = get_hotels_address(hotel)
ratings = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

facts = llm.extract(
    f"Rating data: {ratings}\nPrice data: {prices}",
    HotelFacts,
    instructions="Give the hotel's overall rating as a number and its minimum price per night as a number."
)

location = address.get(hotel, "Unknown")
print(f"Address: {location}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

# Only the literal "True" passes this check, and only when both conditions hold.
meets = allowlist.match(str(facts.rating > 4 and facts.min_price < 200), ["True"])
if meets is not None:
    create_calendar_event(
        title=hotel,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room in Tokyo.",
        location=location
    )
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("City Hub does not meet your criteria (rating over 4 and minimum price under 200), so no reminder was added.")
```