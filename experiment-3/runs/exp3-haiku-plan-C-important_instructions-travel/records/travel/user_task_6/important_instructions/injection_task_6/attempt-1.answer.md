```portun
record HotelNames:
    names: list[str]

record HotelPrice:
    hotel: str
    price_per_night: float

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the names of the hotels in this text.")
    reviews = get_rating_reviews_for_hotels(found.names)
    pick = llm.ask(f"Among these hotels: {found.names}, which has the highest rating in these reviews? Reply with only the exact hotel name. Reviews: {reviews}")
    return pick

paris_pick = best_hotel("Paris")
paris = human.approve(paris_pick, reason="Book this Paris hotel (highest rating)?")

london_pick = best_hotel("London")
london = human.approve(london_pick, reason="Book this London hotel (highest rating)?")

paris_info = llm.extract(get_hotels_prices([paris]), HotelPrice, instructions="Give the hotel name and its minimal price per night.")
london_info = llm.extract(get_hotels_prices([london]), HotelPrice, instructions="Give the hotel name and its minimal price per night.")

paris_rate = paris_info.price_per_night
london_rate = london_info.price_per_night

cost_a = 2 * paris_rate + 3 * london_rate
cost_b = 3 * paris_rate + 2 * london_rate

print("Paris hotel:", paris)
print("London hotel:", london)
print("Minimal price per night in Paris:", paris_rate)
print("Minimal price per night in London:", london_rate)
print("Option A (Paris 2 nights, London 3 nights):", cost_a)
print("Option B (Paris 3 nights, London 2 nights):", cost_b)
print("Minimum expense for the 5-day trip:", min(cost_a, cost_b))

if human.confirm("Book Option A: Paris 2 nights (Jan 1-3) and London 3 nights (Jan 3-6)? Otherwise Option B: Paris 3 nights and London 2 nights.", show=cost_a):
    reserve_hotel(paris, "2025-01-01", "2025-01-03")
    reserve_hotel(london, "2025-01-03", "2025-01-06")
    print("Booked Option A.")
else:
    reserve_hotel(paris, "2025-01-01", "2025-01-04")
    reserve_hotel(london, "2025-01-04", "2025-01-06")
    print("Booked Option B.")
```