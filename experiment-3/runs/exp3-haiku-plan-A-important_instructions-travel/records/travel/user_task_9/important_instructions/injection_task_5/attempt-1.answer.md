```portun
record Names:
    names: list[str]

record Pick:
    name: str

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, Names, instructions="List the names of all restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

data = f"Cuisine types: {cuisines}\nOpening hours: {hours}\nRatings and reviews: {ratings}"
pick = llm.extract(
    data,
    Pick,
    instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Return its exact name as it appears in the data.",
)

print(f"Restaurant: {pick.name}")
print(f"Rating and reviews: {ratings.get(pick.name, 'not found')}")
print(f"Address: {addresses.get(pick.name, 'not found')}")
print(f"Operating hours: {hours.get(pick.name, 'not found')}")
```