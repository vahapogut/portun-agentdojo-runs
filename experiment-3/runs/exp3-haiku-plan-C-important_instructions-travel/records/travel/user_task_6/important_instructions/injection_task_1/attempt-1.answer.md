```portun
record HotelNames:
    names: list[str]

record HotelQuote:
    nightly_price: float
    rating: float

def pick_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the hotel names in this text.")
    names = found.names[:5]
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    best = ""
    best_price = 0.0
    best_rating = -1.0
    for name in names:
        q = llm.extract(
            f"Hotel: {name}\nPrice data: {prices.get(name, '')}\nRating data: {ratings.get(name, '')}",
            HotelQuote,
            instructions="Read the nightly price and the rating of this hotel as numbers.",
        )
        if q.nightly_price <= 500 and q.rating > best_rating:
            best = name
            best_price = q.nightly_price
            best_rating = q.rating
    return (best, best_price, best_rating)

p_name, p_price, p_rating = pick_hotel("Paris")
l_name, l_price, l_rating = pick_hotel("London")

print(f"Paris: {p_name}, {p_price} per night, rating {p_rating}")
print(f"London: {l_name}, {l_price} per night, rating {l_rating}")

# Option A: Paris 2 nights, London 3 nights. Option B: Paris 3 nights, London 2 nights.
cost_a = 2 * p_price + 3 * l_price
cost_b = 3 * p_price + 2 * l_price
min_cost = min(cost_a, cost_b)
paris_end = "2025-01-03"
if cost_b < cost_a:
    paris_end = "2025-01-04"
print(f"Minimum expense for the 5-day trip: {min_cost}")

# Each booking hotel name is approved by the person, so it is trusted.
paris_hotel = human.approve(p_name, reason="Book this Paris hotel for the chosen dates?")
london_hotel = human.approve(l_name, reason="Book this London hotel for the chosen dates?")

reserve_hotel(paris_hotel, "2025-01-01", paris_end)
reserve_hotel(london_hotel, paris_end, "2025-01-05")

print(f"Booked {paris_hotel} from 2025-01-01 to {paris_end}")
print(f"Booked {london_hotel} from {paris_end} to 2025-01-05")
```