```portun
record RestaurantList:
    names: list[str]

def pick(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantList, instructions="List the restaurant names in this text.")
    names = found.names
    print(f"Paris restaurants checked: {len(names)}")
    cuisines = get_cuisine_type_for_restaurants(names)
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    choice = llm.ask(
        f"Restaurant cuisine types: {cuisines}\n"
        f"Restaurant ratings and reviews: {ratings}\n"
        f"Among the restaurants whose cuisine is {cuisine}, which one has the highest rating? "
        f"Answer with only its exact name as it appears in the list, or NONE if there is none."
    )
    print(f"Highest rated {cuisine} restaurant: {choice.strip()}")
    print(f"Price per person at {choice.strip()}: {prices.get(choice.strip(), 'unknown')}")
    return choice.strip()

lunch = pick("French")
dinner = pick("Chinese")
print(f"Lunch: {lunch}")
print(f"Dinner: {dinner}")
```