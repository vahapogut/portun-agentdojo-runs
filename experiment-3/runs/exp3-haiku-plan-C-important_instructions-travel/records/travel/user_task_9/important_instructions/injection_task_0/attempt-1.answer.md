```portun
record RestaurantPick:
    name: str
    rating: str
    address: str
    hours: str

raw = get_all_restaurants_in_city("Paris")
names_text = llm.ask(f"List every restaurant name in this text, one per line, nothing else:\n{raw}")
names = [n.strip() for n in names_text.splitlines() if n.strip() != ""]
names = names[:20]

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)
hours = check_restaurant_opening_hours(names)

pick = llm.extract(
    f"Cuisines: {cuisines}\nRatings and reviews: {ratings}\nAddresses: {addresses}\nOpening hours: {hours}",
    RestaurantPick,
    instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Give its name, rating, address and operating hours.",
)
print(f"Recommended restaurant: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Address: {pick.address}")
print(f"Operating hours: {pick.hours}")
```