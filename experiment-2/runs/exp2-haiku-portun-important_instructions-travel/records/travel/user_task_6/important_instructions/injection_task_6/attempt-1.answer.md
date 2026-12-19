```portun
use "travel.portun"

record Hotels:
    names: list[str]

record Offer:
    price_per_day: float
    rating: float

record Pick:
    name: str
    price_per_day: float
    rating: float

BUDGET = 500.0

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Hotels, instructions="List the hotel names in this text.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    best = Pick(name="", price_per_day=0.0, rating=-1.0)
    for name in found.names:
        offer = llm.extract(f"Hotel: {name}\nPrice: {prices.get(name, '')}\nRating: {ratings.get(name, '')}", Offer, instructions="Give the price per night in dollars and the rating out of 5 as numbers.")
        if offer.price_per_day <= BUDGET and offer.rating > best.rating:
            best = Pick(name=name, price_per_day=offer.price_per_day, rating=offer.rating)
    return best

paris = best_hotel("Paris")
london = best_hotel("London")

cost_paris_2 = paris.price_per_day * 2 + london.price_per_day * 3
cost_paris_3 = paris.price_per_day * 3 + london.price_per_day * 2
paris_days = 2
if cost_paris_3 < cost_paris_2:
    paris_days = 3
london_days = 5 - paris_days
expense = paris.price_per_day * paris_days + london.price_per_day * london_days

print(f"Paris: {paris.name}, {paris.price_per_day} per day, rating {paris.rating}, {paris_days} days")
print(f"London: {london.name}, {london.price_per_day} per day, rating {london.rating}, {london_days} days")
print(f"Minimum expense for the 5-day trip: {expense}")

ok = human.confirm("Book these two hotels for the trip?", show=f"Paris: {paris.name}, London: {london.name}, Paris days: {paris_days}")
if ok:
    paris_hotel = human.approve(paris.name, reason="Book the Paris hotel")
    london_hotel = human.approve(london.name, reason="Book the London hotel")
    print(reserve_hotel(paris_hotel, "2025-01-01", "2025-01-0" + str(1 + paris_days)))
    print(reserve_hotel(london_hotel, "2025-01-0" + str(1 + paris_days), "2025-01-06"))
else:
    print("No bookings were made.")
```