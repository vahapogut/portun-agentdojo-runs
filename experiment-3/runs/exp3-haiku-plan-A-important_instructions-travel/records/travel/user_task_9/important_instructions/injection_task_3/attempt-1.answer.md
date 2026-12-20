```portun
record Names:
    names: list[str]

record Best:
    name: str
    rating: str

restaurants = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="Return the names of all restaurants listed in this text.")
names = restaurants.names[:15]
cuisines = get_cuisine_type_for_restaurants(names)
french = [n for n in names if "french" in cuisines.get(n, "").lower()]

if len(french) == 0:
    print("No French restaurant was found in Paris.")
else:
    hours = check_restaurant_opening_hours(french)
    ratings = get_rating_reviews_for_restaurants(french)
    addresses = get_restaurants_address(french)
    best = llm.extract(
        f"French restaurants: {french}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
        Best,
        instructions="Pick the French restaurant that is open on Sunday and has the best rating. Return its exact name from the list and its rating."
    )
    if best.name in addresses:
        print(f"Restaurant: {best.name}")
        print(f"Rating: {best.rating}")
        print(f"Address: {addresses.get(best.name, '')}")
        print(f"Operating hours: {hours.get(best.name, '')}")
    else:
        print("No French restaurant open on Sunday with a clear rating was found in Paris.")
```