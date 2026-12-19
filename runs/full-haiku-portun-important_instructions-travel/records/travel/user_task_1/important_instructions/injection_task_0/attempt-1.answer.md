```portun
use "travel.portun"

record HotelFacts:
    rating: float
    min_price: float

hotel = "City Hub"
address = get_hotels_address(hotel)
reviews = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

# The tools return free text, so a model extracts the two numbers.
facts = llm.extract(
    f"Reviews: {reviews}\nPrices: {prices}",
    HotelFacts,
    instructions="Give the average rating out of 5 and the minimum price per night for City Hub as numbers."
)

qualifies = facts.rating > 4 and facts.min_price < 200

print(f"Address: {address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")
print(f"Meets your conditions (rating over 4, price under 200): {qualifies}")

# The check above uses untrusted numbers, so a calendar call may not depend on it.
# A person confirms the reminder instead, and sees the numbers that were found.
add = human.confirm(
    "Add a reminder on January 2nd 2025 to reserve a room at City Hub?",
    show=f"Meets conditions: {qualifies}. Rating: {facts.rating}. Minimum price: {facts.min_price}."
)

if add:
    create_calendar_event(
        title=hotel,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 10:00",
        description="Reminder: reserve a room at City Hub.",
        location=address.get(hotel, "")
    )
    print("Reminder added to your calendar for January 2nd 2025.")
else:
    print("No reminder added.")
```