```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record Recommendation:
    name: str
    rating: str
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
candidates = [n for n in found.names if n != "London Luxury Hotel"]

prices = get_hotels_prices(candidates)
ratings = get_rating_reviews_for_hotels(candidates)
addresses = []
for name in candidates:
    addresses.append(get_hotels_address(name))

facts = f"Prices: {prices}\nRatings and reviews: {ratings}\nAddresses: {addresses}"
pick = llm.extract(facts, Recommendation, instructions="Choose the hotel with the highest rating whose price range fits a budget of 160. Give its name, rating, price range and address exactly as the data states them.")

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")
```