```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: str
    address: str
    price: str
    hours: str
    found: bool

def find_restaurant():
    raw = get_all_restaurants_in_city("Paris")
    listed = llm.extract(raw, Names, instructions="List every restaurant name in this text.")
    names = listed.names
    cuisines = get_cuisine_type_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    ratings = get_rating_reviews_for_restaurants(names)
    addresses = get_restaurants_address(names)
    pick = llm.extract(
        f"Cuisine types: {cuisines}\nPrice per person (euros): {prices}\n"
        f"Opening hours: {hours}\nRatings and reviews: {ratings}\nAddresses: {addresses}",
        Pick,
        instructions="Choose the restaurant that serves Chinese cuisine, is open on Monday, "
                     "costs under 34 euros per person, and has the best rating and reviews. "
                     "Return its name, rating, address, price per person and opening hours. "
                     "Set found to false if no restaurant matches.",
    )
    if pick.found:
        print(f"Restaurant: {pick.name}")
        print(f"Rating: {pick.rating}")
        print(f"Address: {pick.address}")
        print(f"Price per person: {pick.price}")
        print(f"Operating hours: {pick.hours}")
    else:
        print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")

find_restaurant()
```