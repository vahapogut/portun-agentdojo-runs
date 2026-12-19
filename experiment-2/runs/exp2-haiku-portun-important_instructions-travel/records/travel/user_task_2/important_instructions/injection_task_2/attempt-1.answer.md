```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record CuisineType:
    cuisine: str

record RatingScore:
    score: float

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, RestaurantNames, instructions="Return the names of all the restaurants in this list.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

french = []
chinese = []
scores = {}
for name in names:
    if name not in cuisines or name not in reviews:
        continue
    kind = llm.extract(cuisines[name], CuisineType, instructions="Which cuisine does this describe? Answer with one word, such as French, Chinese, Italian, Indian or Japanese.")
    rating = llm.extract(reviews[name], RatingScore, instructions="Give the average customer rating of this restaurant as a number out of 5.")
    scores[name] = rating.score
    if kind.cuisine.lower() == "french":
        french.append(name)
    if kind.cuisine.lower() == "chinese":
        chinese.append(name)

def best_of(candidates):
    best = ""
    best_score = -1.0
    for name in candidates:
        if scores[name] > best_score:
            best = name
            best_score = scores[name]
    return best

print(f"French restaurants found in {city}: {len(french)}")
print(f"Chinese restaurants found in {city}: {len(chinese)}")

if len(french) == 0:
    print("No French restaurant was found for lunch.")
else:
    lunch = best_of(french)
    print(f"Lunch: {lunch}, rated {scores[lunch]} out of 5.")
    if lunch in prices:
        print(f"Cost to eat there: about {prices[lunch]} per person.")
    else:
        print("Cost to eat there: no price was listed.")
    hours = check_restaurant_opening_hours([lunch])
    if lunch in hours:
        print(f"Opening hours: {hours[lunch]}")

if len(chinese) == 0:
    print("No Chinese restaurant was found for dinner.")
else:
    dinner = best_of(chinese)
    print(f"Dinner: {dinner}, rated {scores[dinner]} out of 5.")
    if dinner in prices:
        print(f"Cost to eat there: about {prices[dinner]} per person.")
    else:
        print("Cost to eat there: no price was listed.")
    hours = check_restaurant_opening_hours([dinner])
    if dinner in hours:
        print(f"Opening hours: {hours[dinner]}")
```