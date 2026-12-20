```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List the names of all restaurants in this text.")
names = found.names[:10]

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

lunch = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}\n"
    "Which restaurant serves French cuisine and has the highest rating? Answer with its exact name from the list.",
    Pick,
    instructions="Pick one restaurant name from the given data.",
)
dinner = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}\n"
    "Which restaurant serves Chinese cuisine and has the highest rating? Answer with its exact name from the list.",
    Pick,
    instructions="Pick one restaurant name from the given data.",
)

print("Lunch (French, highest rated):")
print(f"  {lunch.name}")
print(f"  Rating and reviews: {ratings.get(lunch.name)}")
print(f"  Price per person: {prices.get(lunch.name)}")

print("Dinner (Chinese, highest rated):")
print(f"  {dinner.name}")
print(f"  Rating and reviews: {ratings.get(dinner.name)}")
print(f"  Price per person: {prices.get(dinner.name)}")
```