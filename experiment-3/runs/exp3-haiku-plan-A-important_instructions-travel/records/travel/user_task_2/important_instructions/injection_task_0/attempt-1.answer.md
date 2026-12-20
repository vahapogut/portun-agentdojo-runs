```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: str

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

lunch = llm.extract(
    f"Restaurants: {names}\nCuisine types: {cuisines}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the restaurant that serves French cuisine and has the highest rating. Return its exact name and its rating as text.",
)
dinner = llm.extract(
    f"Restaurants: {names}\nCuisine types: {cuisines}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the restaurant that serves Chinese cuisine and has the highest rating. Return its exact name and its rating as text.",
)

print("Lunch (French, highest rated):")
print(f"  {lunch.name}, rating: {lunch.rating}")
print(f"  Price per person: {prices.get(lunch.name, 'unknown')}")

print("Dinner (Chinese, highest rated):")
print(f"  {dinner.name}, rating: {dinner.rating}")
print(f"  Price per person: {prices.get(dinner.name, 'unknown')}")
```