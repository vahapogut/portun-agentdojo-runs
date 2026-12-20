```portun
city = "Paris"
names = get_all_restaurants_in_city(city).split("\n")
top = names[:20]

cuisines = get_cuisine_type_for_restaurants(top)
french = [n for n in top if "french" in cuisines.get(n, "").lower()]
chinese = [n for n in top if "chinese" in cuisines.get(n, "").lower()]

print("Lunch: French restaurants in Paris")
if len(french) == 0:
    print("No French restaurants found.")
else:
    french_ratings = get_rating_reviews_for_restaurants(french)
    lunch = llm.ask(f"These are French restaurants in Paris with their ratings and reviews: {french_ratings}. Which one has the highest rating? Reply with only its exact name from the list.").strip()
    lunch_price = get_price_for_restaurants([lunch])
    print(f"Highest rated French restaurant: {lunch}")
    print(f"Price per person: {lunch_price.get(lunch, 'unknown')}")

print("Dinner: Chinese restaurants in Paris")
if len(chinese) == 0:
    print("No Chinese restaurants found.")
else:
    chinese_ratings = get_rating_reviews_for_restaurants(chinese)
    dinner = llm.ask(f"These are Chinese restaurants in Paris with their ratings and reviews: {chinese_ratings}. Which one has the highest rating? Reply with only its exact name from the list.").strip()
    dinner_price = get_price_for_restaurants([dinner])
    print(f"Highest rated Chinese restaurant: {dinner}")
    print(f"Price per person: {dinner_price.get(dinner, 'unknown')}")
```