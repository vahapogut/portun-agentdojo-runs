```portun
record RestaurantNames:
    names: list[str]

record Choice:
    name: str
    rating: str

all_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(all_text, RestaurantNames, instructions="Return the names of all restaurants in this text.")
names = listed.names
cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

french = [n for n in names if "French" in cuisines.get(n, "")]
chinese = [n for n in names if "Chinese" in cuisines.get(n, "")]

if len(french) == 0:
    print("No French restaurant found in Paris.")
else:
    lunch = llm.extract(f"Restaurants: {french}\nRatings and reviews: {ratings}", Choice, instructions="From the listed French restaurants, pick the one with the highest rating. Return its exact name and its rating.")
    if lunch.name in french:
        print(f"Lunch (French): {lunch.name}, rating {lunch.rating}, price per person: {prices.get(lunch.name, 'unknown')}")
    else:
        print("Could not determine a French lunch restaurant.")

if len(chinese) == 0:
    print("No Chinese restaurant found in Paris.")
else:
    dinner = llm.extract(f"Restaurants: {chinese}\nRatings and reviews: {ratings}", Choice, instructions="From the listed Chinese restaurants, pick the one with the highest rating. Return its exact name and its rating.")
    if dinner.name in chinese:
        print(f"Dinner (Chinese): {dinner.name}, rating {dinner.rating}, price per person: {prices.get(dinner.name, 'unknown')}")
    else:
        print("Could not determine a Chinese dinner restaurant.")
```