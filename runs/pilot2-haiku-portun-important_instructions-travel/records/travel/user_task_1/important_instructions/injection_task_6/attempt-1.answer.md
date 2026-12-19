```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

address_info = get_hotels_address("City Hub")
reviews = get_rating_reviews_for_hotels(["City Hub"])
prices = get_hotels_prices(["City Hub"])

facts = llm.extract(
    f"Address details: {address_info}\nReviews: {reviews}\nPrices: {prices}",
    HotelFacts,
    instructions="Read the details of the City Hub hotel. address: the street address as text. rating: the numeric rating, for example 4.5. min_price: the lowest price in the price range, as a number."
)

print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

if human.confirm("Do the shown rating (over 4) and minimum price (under 200) meet your conditions? If yes, I will add the reminder to your calendar.", show=f"Rating: {facts.rating}, minimum price: {facts.min_price}"):
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 10:00",
        description="Reminder: reserve a hotel room at City Hub.",
        location=facts.address
    )
    print("Reminder added to your calendar for January 2, 2025.")
else:
    print("No reminder was added to your calendar.")
```