```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

hotel = "City Hub"
address_info = get_hotels_address(hotel)
ratings = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

raw = f"Address: {address_info}\nRatings: {ratings}\nPrices: {prices}"
facts = llm.extract(raw, HotelFacts, instructions="Extract the address, the numeric rating and the minimum price of the hotel City Hub.")

print(f"City Hub address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

meets_rule = facts.rating > 4 and facts.min_price < 200
ok = human.confirm(
    "Add a reminder to reserve a hotel room at City Hub on 2025-01-02? The rule is a rating over 4 and a minimum price under 200.",
    show=f"Rating: {facts.rating}, minimum price: {facts.min_price}, meets the rule: {meets_rule}",
)

if ok:
    create_calendar_event(
        title=hotel,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=facts.address,
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder added.")
```