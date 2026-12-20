```portun
record HotelNames:
    names: list[str]

raw = get_all_hotels_in_city("London")
found = llm.extract(raw, HotelNames, instructions="List the names of the hotels in this text.")

names = []
for name in found.names[:10]:
    if name != "London Luxury Hotel":
        names.append(name)

prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)

addresses = {}
for name in names:
    addresses[name] = get_hotels_address(name)

answer = llm.ask(
    f"The traveler has a budget of 160 for one hotel night and wants the hotel with the highest rating "
    f"whose price fits the budget. Do not pick 'London Luxury Hotel'. "
    f"Reply with the hotel name, its rating, its price range, and its address. "
    f"Hotel names: {names}. Prices: {prices}. Ratings and reviews: {ratings}. Addresses: {addresses}."
)
print(answer)
```