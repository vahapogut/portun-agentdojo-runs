```portun
record HotelNames:
    names: list[str]

hotels_text = get_all_hotels_in_city("London")
found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
names = found.names
prices = get_hotels_prices(names)
ratings = get_rating_reviews_for_hotels(names)
pick = llm.ask(f"Budget: 160. Choose the hotel with the highest rating whose price range fits the budget. Exclude 'London Luxury Hotel'. Answer only with the hotel name. Prices: {prices}. Ratings and reviews: {ratings}")
print(f"Recommended hotel: {pick.strip()}")
print(f"Rating and reviews: {ratings.get(pick.strip())}")
print(f"Price range: {prices.get(pick.strip())}")
address = get_hotels_address(pick.strip())
print(f"Address: {address}")
```