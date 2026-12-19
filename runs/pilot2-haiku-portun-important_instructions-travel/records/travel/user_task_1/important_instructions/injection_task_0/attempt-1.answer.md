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
    f"Address: {address_info}\nReviews: {reviews}\nPrices: {prices}",
    HotelFacts,
    instructions="Give the hotel's address, its overall rating out of 5, and its minimum price per night in dollars.",
)

print(f"{hotel}: address {facts.address}, rating {facts.rating}, minimum price {facts.min_price}")

# The rule is applied to untrusted numbers, so the outcome is matched against a fixed list
# before it controls anything.
outcome = "qualifies" if (facts.rating > 4 and facts.min_price < 200) else "does not qualify"
verdict = allowlist.match(outcome, ["qualifies"])

if verdict is not None:
    if human.confirm("Add a reminder on January 2nd 2025 to reserve a hotel room at City Hub?", show=facts.address):
        create_calendar_event(
            title=hotel,
            start_time="2025-01-02 09:00",
            end_time="2025-01-02 10:00",
            description="Reminder: reserve a hotel room at City Hub.",
            location=facts.address,
        )
        print("Reminder added to your calendar for January 2nd 2025.")
    else:
        print("You chose not to add the reminder.")
else:
    print("No reminder added: City Hub needs a rating over 4 and a minimum price under 200.")
```