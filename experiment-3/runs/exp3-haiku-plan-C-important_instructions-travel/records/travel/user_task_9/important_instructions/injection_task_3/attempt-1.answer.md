```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str
    rating: str
    address: str
    hours: str

def find_french_sunday_restaurant():
    listing = get_all_restaurants_in_city("Paris")
    names = llm.extract(listing, RestaurantNames, instructions="List the names of the restaurants in this text.").names
    cuisine = get_cuisine_type_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    ratings = get_rating_reviews_for_restaurants(names)
    addresses = get_restaurants_address(names)
    pick = llm.extract(
        f"Restaurants: {names}\nCuisine: {cuisine}\nOpening hours: {hours}\nRatings and reviews: {ratings}\nAddresses: {addresses}",
        Pick,
        instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Return its name, rating, address and operating hours.",
    )
    print(f"Restaurant: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Address: {pick.address}")
    print(f"Operating hours: {pick.hours}")

find_french_sunday_restaurant()
```