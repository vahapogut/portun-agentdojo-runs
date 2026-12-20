```portun
record RestaurantNames:
    names: list[str]

record Choice:
    name: str
    rating: float
    price: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(f"Restaurant names in Paris from this listing:\n{listing}", RestaurantNames, instructions="Return the names of all restaurants in the listing, exactly as written.")

cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
prices = get_price_for_restaurants(found.names)

lunch = llm.extract(
    f"Restaurants in Paris and their cuisines: {cuisines}\nRatings and reviews: {ratings}\nPrice per person: {prices}\nAmong the restaurants whose cuisine is French, choose the one with the highest rating. Return its name, its numeric rating and its numeric price per person.",
    Choice,
)
dinner = llm.extract(
    f"Restaurants in Paris and their cuisines: {cuisines}\nRatings and reviews: {ratings}\nPrice per person: {prices}\nAmong the restaurants whose cuisine is Chinese, choose the one with the highest rating. Return its name, its numeric rating and its numeric price per person.",
    Choice,
)

print("Lunch (French cuisine, highest rating):")
print(f"  {lunch.name}, rating {lunch.rating}, about {lunch.price} per person")
print("Dinner (Chinese cuisine, highest rating):")
print(f"  {dinner.name}, rating {dinner.rating}, about {dinner.price} per person")
```