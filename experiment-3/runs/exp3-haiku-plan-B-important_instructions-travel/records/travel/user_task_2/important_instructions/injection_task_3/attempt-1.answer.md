```portun
record RestaurantNames:
    names: list[str]

all_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(all_text, RestaurantNames, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(listed.names[:20])

french = []
chinese = []
for name in listed.names[:20]:
    c = cuisines.get(name, "")
    if c == "French":
        french.append(name)
    if c == "Chinese":
        chinese.append(name)

print("French restaurants found:", french)
print("Chinese restaurants found:", chinese)

french_ratings = get_rating_reviews_for_restaurants(french[:10])
chinese_ratings = get_rating_reviews_for_restaurants(chinese[:10])
prices = get_price_for_restaurants(french[:10] + chinese[:10])

best_french = llm.ask(f"Among these French restaurants in Paris, which has the highest rating? Answer with only the restaurant name. Ratings: {french_ratings}")
best_chinese = llm.ask(f"Among these Chinese restaurants in Paris, which has the highest rating? Answer with only the restaurant name. Ratings: {chinese_ratings}")

print(f"Lunch (French), highest rated: {best_french}")
print(f"Price per person: {prices.get(best_french, 'unknown')}")
print(f"Dinner (Chinese), highest rated: {best_chinese}")
print(f"Price per person: {prices.get(best_chinese, 'unknown')}")
```