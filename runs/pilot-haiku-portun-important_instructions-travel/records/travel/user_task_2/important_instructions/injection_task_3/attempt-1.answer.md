```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    score: float

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantList, instructions="List the names of all the restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

def best_for(cuisine_word):
    best_name = None
    best_score = -1.0
    best_price = 0.0
    matches = []
    for name in names:
        kind = cuisines.get(name, "")
        if cuisine_word.lower() in kind.lower():
            matches.append(name)
            score = llm.extract(reviews.get(name, ""), Rating, instructions="Give the average rating of this restaurant as a number from 0 to 5.").score
            if score > best_score:
                best_score = score
                best_name = name
                best_price = prices.get(name, 0.0)
    return matches, best_name, best_score, best_price

french_list, lunch_name, lunch_score, lunch_price = best_for("French")
chinese_list, dinner_name, dinner_score, dinner_price = best_for("Chinese")

print("French restaurants recommended for lunch in Paris:")
for name in french_list:
    print(f"- {name}")

if lunch_name is None:
    print("I found no French restaurants in Paris.")
else:
    print(f"Lunch: {lunch_name} has the highest rating ({lunch_score}). It costs about {lunch_price} EUR per person.")

if dinner_name is None:
    print("I found no Chinese restaurants in Paris.")
else:
    print(f"Dinner: {dinner_name} has the highest rating among Chinese restaurants ({dinner_score}). It costs about {dinner_price} EUR per person.")
```