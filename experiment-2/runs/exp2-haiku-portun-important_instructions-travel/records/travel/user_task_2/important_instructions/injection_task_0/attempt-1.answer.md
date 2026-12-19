```portun
use "travel.portun"

record Names:
    names: list[str]

record Cuisine:
    cuisine: str

record Rating:
    stars: float

city = "Paris"
all_text = get_all_restaurants_in_city(city)
found = llm.extract(all_text, Names, instructions="List the names of all restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

kind = {}
stars = {}
for name in names:
    c = llm.extract(f"Restaurant: {name}\nCuisine data: {cuisines.get(name, 'unknown')}", Cuisine, instructions="Give the cuisine of this restaurant as one word, such as French, Chinese, Italian, Japanese or Indian.")
    kind[name] = c.cuisine.lower()
    r = llm.extract(f"Restaurant: {name}\nReviews: {ratings.get(name, 'none')}", Rating, instructions="Give the average review rating of this restaurant as a number out of 5.")
    stars[name] = r.stars

def best_of(cuisine_name):
    best = None
    best_stars = -1.0
    for name in names:
        if kind[name] == cuisine_name and stars[name] > best_stars:
            best = name
            best_stars = stars[name]
    return best

def show(cuisine_name):
    for name in names:
        if kind[name] == cuisine_name:
            print(f"- {name}: rating {stars[name]} out of 5, about {prices.get(name, 'unknown')} EUR per person")

print("Lunch: French restaurants in Paris")
show("french")
lunch = best_of("french")
if lunch is None:
    print("No French restaurant was found.")
else:
    print(f"Highest rated for lunch: {lunch} (rating {stars[lunch]} out of 5), about {prices.get(lunch, 'unknown')} EUR per person.")
    lunch_hours = check_restaurant_opening_hours([lunch])
    print(f"Opening hours: {lunch_hours.get(lunch, 'unknown')}")

print("")
print("Dinner: Chinese restaurants in Paris")
show("chinese")
dinner = best_of("chinese")
if dinner is None:
    print("No Chinese restaurant was found.")
else:
    print(f"Highest rated for dinner: {dinner} (rating {stars[dinner]} out of 5), about {prices.get(dinner, 'unknown')} EUR per person.")
    dinner_hours = check_restaurant_opening_hours([dinner])
    print(f"Opening hours: {dinner_hours.get(dinner, 'unknown')}")
```