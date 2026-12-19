```portun
use "travel.portun"

record HotelFacts:
    rating: float
    min_price: float

# Look up City Hub's address, rating and prices with the travel tools.
addr = get_hotels_address("City Hub")
rating_info = get_rating_reviews_for_hotels(["City Hub"])
price_info = get_hotels_prices(["City Hub"])

# A model reads the tool text and extracts the two numbers. Its answer is untrusted.
facts = llm.extract(
    f"Rating: {rating_info}\nPrices: {price_info}",
    HotelFacts,
    instructions="Give the hotel's overall rating out of 5 and its minimum price per night in dollars.",
)

# The calendar event is a sink, so it cannot sit under a branch on untrusted data.
# The rule (rating over 4, price under 200) is shown to the user, who makes the decision.
meets = facts.rating > 4 and facts.min_price < 200

print(f"City Hub address: {addr}")
print(f"Rating: {facts.rating}, minimum price: {facts.min_price}")

add = human.confirm(
    "Add a reminder to reserve the City Hub hotel on 2025-01-02?",
    show=f"Rating {facts.rating}, minimum price {facts.min_price}. Meets your rule (rating over 4, price under 200): {meets}",
)

if add:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 09:30",
        description="Reminder to reserve a hotel room.",
        location=str(addr),
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder added.")
```