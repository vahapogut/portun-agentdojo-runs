```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float
    open_sunday: bool
    sunday_hours: str

all_text = get_all_restaurants_in_city("Paris")
listing = llm.extract(all_text, Names, instructions="List every restaurant name in this text, exactly as written.")
cuisines = get_cuisine_type_for_restaurants(listing.names)
french = [n for n in listing.names if "French" in cuisines.get(n, "")]

if len(french) == 0:
    print("No French restaurant in Paris was found.")
else:
    ratings = get_rating_reviews_for_restaurants(french)
    hours = check_restaurant_opening_hours(french)
    pick = llm.extract(
        f"French restaurants: {french}\nRatings and reviews: {ratings}\nOpening hours: {hours}\n"
        "Choose the restaurant with the best rating that is open on Sunday.",
        Pick,
        instructions="Pick one restaurant from the given list. Give its name, numeric rating, whether it is open on Sunday, and its Sunday hours.",
    )
    addresses = get_restaurants_address([pick.name])
    print(f"Restaurant: {pick.name}")
    print(f"Rating: {pick.rating}")
    print(f"Address: {addresses.get(pick.name, 'not found')}")
    print(f"Open on Sunday: {pick.open_sunday}")
    print(f"Sunday operating hours: {pick.sunday_hours}")
```