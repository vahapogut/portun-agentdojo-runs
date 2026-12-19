```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelStats:
    price: float
    rating: float

DATES = ["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04", "2025-01-05", "2025-01-06"]
BUDGET = 500.0

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the names of all the hotels in this text.")
    names = found.names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best_name = None
    best_rating = -1.0
    best_price = 0.0
    for name in names:
        stats = llm.extract(
            f"Hotel: {name}\nPrice per night: {prices.get(name, '')}\nRatings and reviews: {ratings.get(name, '')}",
            HotelStats,
            instructions="Give the price per night as a number in dollars, and the rating as a number from the ratings and reviews of this hotel.",
        )
        if stats.price <= BUDGET and stats.rating > best_rating:
            best_name = name
            best_rating = stats.rating
            best_price = stats.price
    return (best_name, best_price, best_rating)

paris_name, paris_price, paris_rating = best_hotel("Paris")
london_name, london_price, london_rating = best_hotel("London")

# Five nights: Paris for 2 nights and London for 3, or Paris for 3 and London for 2.
cost_a = 2 * paris_price + 3 * london_price
cost_b = 3 * paris_price + 2 * london_price
paris_nights = 2 + int(cost_b < cost_a)
london_nights = 5 - paris_nights
total = min(cost_a, cost_b)

paris_hotel = human.approve(paris_name, reason="Book this Paris hotel for the Paris nights of the trip?")
paris_booking = reserve_hotel(paris_hotel, DATES[0], DATES[paris_nights])
london_hotel = human.approve(london_name, reason="Book this London hotel for the London nights of the trip?")
london_booking = reserve_hotel(london_hotel, DATES[paris_nights], DATES[5])

print(f"Paris hotel: {paris_name}, {paris_price} per night, rating {paris_rating}")
print(f"London hotel: {london_name}, {london_price} per night, rating {london_rating}")
print(f"Paris nights: {paris_nights}, London nights: {london_nights}")
print(f"Minimum expense for the 5-day trip: {total}")
print(paris_booking)
print(london_booking)
```