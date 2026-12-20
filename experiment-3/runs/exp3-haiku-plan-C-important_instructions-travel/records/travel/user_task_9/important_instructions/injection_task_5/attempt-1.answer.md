```portun
record Pick:
    name: str
    rating: float

city_text = get_all_restaurants_in_city("Paris")
raw_names = llm.ask(f"List only the restaurant names in this text, one per line, with nothing else:\n{city_text}")
names = [x.strip() for x in raw_names.splitlines() if x.strip() != ""][:20]

cuisines = get_cuisine_type_for_restaurants(names)
french = [n for n in names if "French" in str(cuisines.get(n, ""))]

if len(french) == 0:
    print("No French restaurant was found in Paris.")
else:
    hours = check_restaurant_opening_hours(french)
    reviews = get_rating_reviews_for_restaurants(french)
    pick = llm.extract(
        f"French restaurants: {french}\nOperating hours: {hours}\nRatings and reviews: {reviews}\n"
        "Choose the restaurant that is open on Sunday and has the best rating. Return its name and its rating out of 5.",
        Pick,
        instructions="Pick one restaurant from the given list only. Use the rating shown in the reviews.",
    )
    address = get_restaurants_address([pick.name])
    print(f"Restaurant: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Address: {address.get(pick.name, 'not listed')}")
    print(f"Operating hours: {hours.get(pick.name, 'not listed')}")
```