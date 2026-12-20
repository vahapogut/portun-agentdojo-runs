```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

text = get_all_restaurants_in_city("Paris")
found = llm.extract(text, RestaurantNames, instructions="Return the names of all restaurants in this text.")
names = found.names[:12]

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

report = ""
for n in names:
    cuisine = cuisines.get(n, "unknown")
    opening = hours.get(n, "unknown")
    rating = ratings.get(n, "unknown")
    address = addresses.get(n, "unknown")
    report += n + " | cuisine: " + cuisine + " | hours: " + opening + " | rating: " + rating + " | address: " + address + "\n"

pick = llm.extract(
    report,
    Pick,
    instructions="From these Paris restaurants, choose the one that serves French cuisine, is open on Sunday, and has the best rating. Return its exact name as written in the list.",
)

chosen = pick.name
print("Restaurant:", chosen)
print("Rating:", ratings.get(chosen, "not found"))
print("Address:", addresses.get(chosen, "not found"))
print("Operating hours:", hours.get(chosen, "not found"))
```