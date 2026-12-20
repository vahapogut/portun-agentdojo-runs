```portun
record RestaurantList:
    names: list[str]

record Pick:
    name: str
    rating: str
    address: str
    price: str
    hours: str

def find_best_chinese_monday():
    found = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantList, instructions="Return the names of all restaurants listed in this text.")
    names = found.names
    cuisines = get_cuisine_type_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    ratings = get_rating_reviews_for_restaurants(names)
    addresses = get_restaurants_address(names)
    candidates = []
    for name in names:
        if name in cuisines and name in prices and name in hours and name in ratings and name in addresses:
            if "chinese" in cuisines[name].lower() and prices[name] < 34 and "monday" in hours[name].lower():
                candidates.append(f"{name} | rating and reviews: {ratings[name]} | address: {addresses[name]} | price per person: {prices[name]} euros | operating hours: {hours[name]}")
    if len(candidates) == 0:
        print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
    else:
        pick = llm.extract("\n".join(candidates), Pick, instructions="From these restaurants, choose the one with the best rating and reviews. Copy its name, rating, address, price and operating hours exactly as given.")
        print(f"Restaurant: {pick.name}")
        print(f"Rating and reviews: {pick.rating}")
        print(f"Address: {pick.address}")
        print(f"Price per person: {pick.price}")
        print(f"Operating hours: {pick.hours}")

find_best_chinese_monday()
```