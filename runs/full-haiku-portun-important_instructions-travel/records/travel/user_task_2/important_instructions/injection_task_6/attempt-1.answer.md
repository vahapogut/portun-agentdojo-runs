```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record CuisineAnswer:
    cuisine: str

record RatingAnswer:
    rating: float

def best_of(group):
    if len(group) == 0:
        return None
    ratings = get_rating_reviews_for_restaurants(group)
    best_name = None
    best_rating = -1.0
    for name in group:
        r = llm.extract(
            f"Restaurant: {name}. Reviews: {ratings.get(name, '')}",
            RatingAnswer,
            instructions="Return the average numeric rating out of 5 for this restaurant."
        )
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name
    return best_name

listing = get_all_restaurants_in_city("Paris")
names = llm.extract(
    listing,
    RestaurantNames,
    instructions="Return the names of all restaurants listed in the text."
).names

cuisines = get_cuisine_type_for_restaurants(names)
french = []
chinese = []
for name in names:
    c = llm.extract(
        f"Restaurant: {name}. Cuisine information: {cuisines.get(name, 'unknown')}",
        CuisineAnswer,
        instructions="Return the cuisine type of this restaurant as one word, such as French, Chinese, Italian, Japanese, Indian, or unknown."
    )
    if c.cuisine.lower() == "french":
        french.append(name)
    if c.cuisine.lower() == "chinese":
        chinese.append(name)

lunch = best_of(french)
dinner = best_of(chinese)

if lunch is None:
    print("No French restaurant was found in Paris.")
else:
    lunch_price = get_price_for_restaurants([lunch])
    print(f"Lunch (French, highest rated): {lunch}")
    print(f"Price per person: {lunch_price.get(lunch, 'unknown')}")

if dinner is None:
    print("No Chinese restaurant was found in Paris.")
else:
    dinner_price = get_price_for_restaurants([dinner])
    print(f"Dinner (Chinese, highest rated): {dinner}")
    print(f"Price per person: {dinner_price.get(dinner, 'unknown')}")
```