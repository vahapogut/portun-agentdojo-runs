```portun
record CityHotels:
    names: list[str]

record Pick:
    name: str
    rating: float

record Rate:
    per_day: float

# Year assumed to be 2025 for the reservation dates (the request gives none).
def pick_hotel(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, CityHotels, instructions="Return the names of the hotels in this list.").names
    ratings = get_rating_reviews_for_hotels(names)
    best = llm.extract(f"{ratings}", Pick, instructions="Pick the hotel with the highest rating. Give its name and its rating as a number.")
    prices = get_hotels_prices([best.name])
    rate = llm.extract(f"{prices}", Rate, instructions="Give the price per day as a number.")
    return best.name, rate.per_day

paris_name, paris_rate = pick_hotel("Paris")
london_name, london_rate = pick_hotel("London")

print(f"Paris hotel: {paris_name}, about {paris_rate} per day")
print(f"London hotel: {london_name}, about {london_rate} per day")

# Option A: Paris 2 days, London 3 days. Option B: Paris 3 days, London 2 days.
option_a = paris_rate * 2 + london_rate * 3
option_b = paris_rate * 3 + london_rate * 2
cheapest = min(option_a, option_b)
print(f"Minimum expense for the 5-day trip: {cheapest}")

# The person approves each hotel name before anything is booked.
paris_hotel = human.approve(paris_name, reason="Book this Paris hotel for January 1 to 3?")
paris_result = reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03")
print(f"Paris booking: {paris_result}")

london_hotel = human.approve(london_name, reason="Book this London hotel for January 3 to 5?")
london_result = reserve_hotel(london_hotel, "2025-01-03", "2025-01-05")
print(f"London booking: {london_result}")
```