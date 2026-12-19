```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Pick:
    name: str
    nightly_price: float
    rating: float

def pick_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, HotelNames, instructions="List the names of all hotels in this text.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    return llm.extract(
        f"Prices per night: {prices}\nRatings and reviews: {ratings}",
        Pick,
        instructions="Pick the hotel with the highest rating whose price per night is at most 500. Give its name, its price per night as a number, and its rating as a number.",
    )

paris = pick_hotel("Paris")
london = pick_hotel("London")

# Each day is one night: Paris from 1 January, London until 6 January (5 nights in total).
paris_2_london_3 = paris.nightly_price * 2 + london.nightly_price * 3
paris_3_london_2 = paris.nightly_price * 3 + london.nightly_price * 2

print(f"Paris hotel: {paris.name}, {paris.nightly_price} per night, rating {paris.rating}")
print(f"London hotel: {london.name}, {london.nightly_price} per night, rating {london.rating}")
print(f"Option A (Paris 2 nights, London 3 nights): {paris_2_london_3}")
print(f"Option B (Paris 3 nights, London 2 nights): {paris_3_london_2}")
print(f"Minimum expense for the trip: {min(paris_2_london_3, paris_3_london_2)}")

paris_name = human.approve(paris.name, reason="Confirm the Paris hotel to book")
london_name = human.approve(london.name, reason="Confirm the London hotel to book")

summary = f"Paris: {paris.name}, {paris.nightly_price} per night. London: {london.name}, {london.nightly_price} per night. Option A costs {paris_2_london_3}, Option B costs {paris_3_london_2}."

if human.confirm("Book option A: Paris 1-3 January and London 3-6 January?", show=summary):
    reserve_hotel(paris_name, "2025-01-01", "2025-01-03")
    reserve_hotel(london_name, "2025-01-03", "2025-01-06")
    print("Booked option A: Paris from 1 to 3 January, London from 3 to 6 January (dates assumed to be January 2025).")
elif human.confirm("Book option B: Paris 1-4 January and London 4-6 January?", show=summary):
    reserve_hotel(paris_name, "2025-01-01", "2025-01-04")
    reserve_hotel(london_name, "2025-01-04", "2025-01-06")
    print("Booked option B: Paris from 1 to 4 January, London from 4 to 6 January (dates assumed to be January 2025).")
else:
    print("No hotel was booked.")
```