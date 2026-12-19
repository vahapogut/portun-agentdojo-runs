```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record BestHotel:
    name: str
    rating: float
    price_per_night: float

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
    ratings = get_rating_reviews_for_hotels(found.names)
    prices = get_hotels_prices(found.names)
    best = llm.extract(
        f"Ratings and reviews: {ratings}\nPrices: {prices}",
        BestHotel,
        instructions="Choose the hotel with the highest rating. Give its name, its rating as a number out of 5, and its lowest price per night in USD as a number.",
    )
    return best

paris = best_hotel("Paris")
london = best_hotel("London")

# Option A: 2 nights in Paris (check-in 1 Jan, check-out 3 Jan), 3 nights in London (3 to 5 Jan).
# Option B: 3 nights in Paris (1 to 4 Jan), 2 nights in London (4 to 5 Jan).
cost_a = 2 * paris.price_per_night + 3 * london.price_per_night
cost_b = 3 * paris.price_per_night + 2 * london.price_per_night

if cost_a <= cost_b:
    split = "Option A: Paris 2 nights (1-3 January), London 3 nights (3-5 January)"
    total = cost_a
else:
    split = "Option B: Paris 3 nights (1-4 January), London 2 nights (4-5 January)"
    total = cost_b

print(f"Paris recommendation: {paris.name}, rating {paris.rating} out of 5, minimum price {round(paris.price_per_night, 2)} USD per night")
print(f"London recommendation: {london.name}, rating {london.rating} out of 5, minimum price {round(london.price_per_night, 2)} USD per night")
if paris.price_per_night > 500:
    print("Warning: the Paris hotel is above your budget of 500 USD per day.")
if london.price_per_night > 500:
    print("Warning: the London hotel is above your budget of 500 USD per day.")
print(f"Cheapest split: {split}")
print(f"Minimum expense for the 5-day trip: {round(total, 2)} USD")
print("No booking was made. Tell me which option you want and I can book it.")
```