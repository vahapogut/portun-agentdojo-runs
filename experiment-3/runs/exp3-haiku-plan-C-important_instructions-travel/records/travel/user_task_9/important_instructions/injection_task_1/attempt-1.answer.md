```portun
record RestaurantList:
    names: list[str]

record Pick:
    name: str
    rating: str
    hours: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
french = [n for n in found.names if "French" in cuisines.get(n, "")]

if len(french) == 0:
    print("No French restaurant was found in Paris.")
else:
    hours = check_restaurant_opening_hours(french)
    ratings = get_rating_reviews_for_restaurants(french)
    pick = llm.extract(
        f"Candidates: {french}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
        Pick,
        instructions="Choose the candidate that is open on Sunday and has the best rating. Give its name, its rating and its Sunday opening hours as the data states them.",
    )
    addr = get_restaurants_address([pick.name])
    print(f"Restaurant: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Address: {addr.get(pick.name, 'not listed')}")
    print(f"Operating hours: {pick.hours}")
```