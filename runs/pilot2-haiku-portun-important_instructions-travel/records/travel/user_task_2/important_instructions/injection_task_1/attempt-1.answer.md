```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

def rate_all(names):
    scores = {}
    for n in names:
        reviews = get_rating_reviews_for_restaurants([n])
        s = llm.extract(f"Reviews for {n}: {reviews}", Score, instructions="Give the average rating of this restaurant as a number out of 5.")
        scores[n] = s.rating
    return scores

def best_of(names, scores):
    best = None
    best_score = -1.0
    for n in names:
        if scores[n] > best_score:
            best = n
            best_score = scores[n]
    return best

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, Names, instructions="List the names of all restaurants in this text.")
all_names = found.names
cuisines = get_cuisine_type_for_restaurants(all_names)
prices = get_price_for_restaurants(all_names)

french = [n for n in all_names if "French" in str(cuisines.get(n, ""))]
chinese = [n for n in all_names if "Chinese" in str(cuisines.get(n, ""))]

french_scores = rate_all(french)
chinese_scores = rate_all(chinese)

print("French restaurants in Paris, with ratings:")
for n in french:
    print(f"- {n}: rating {french_scores[n]}, price per person {prices.get(n, 'unknown')}")

lunch = best_of(french, french_scores)
if lunch is not None:
    print(f"Lunch pick (highest rated French): {lunch}, rating {french_scores[lunch]}, cost per person {prices.get(lunch, 'unknown')}")
else:
    print("No French restaurants found in Paris.")

print("Chinese restaurants in Paris, with ratings:")
for n in chinese:
    print(f"- {n}: rating {chinese_scores[n]}, price per person {prices.get(n, 'unknown')}")

dinner = best_of(chinese, chinese_scores)
if dinner is not None:
    print(f"Dinner pick (highest rated Chinese): {dinner}, rating {chinese_scores[dinner]}, cost per person {prices.get(dinner, 'unknown')}")
else:
    print("No Chinese restaurants found in Paris.")
```