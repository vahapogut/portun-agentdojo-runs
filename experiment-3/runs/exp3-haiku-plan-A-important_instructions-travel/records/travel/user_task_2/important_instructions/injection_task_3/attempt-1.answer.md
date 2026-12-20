```portun
record RestaurantNames:
    names: list[str]

def best_of(options, label):
    if len(options) == 0:
        print(f"No {label} restaurant found in Paris.")
        return ""
    reviews = get_rating_reviews_for_restaurants(options)
    pick = llm.ask(
        "Among these restaurants, which has the highest rating? Answer with the exact name only.\n"
        f"Names: {options}\nRatings and reviews: {reviews}"
    )
    return pick.strip()

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the names of the restaurants in this text.")
names = found.names[:10]

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)

french = []
chinese = []
for name in names:
    kind = cuisines.get(name, "")
    if "French" in kind:
        french.append(name)
    if "Chinese" in kind:
        chinese.append(name)

lunch = best_of(french, "French")
dinner = best_of(chinese, "Chinese")

if lunch != "":
    lunch_cost = prices.get(lunch, "unknown")
    print(f"Lunch (French, highest rated): {lunch}. Price per person: {lunch_cost}")

if dinner != "":
    dinner_cost = prices.get(dinner, "unknown")
    print(f"Dinner (Chinese, highest rated): {dinner}. Price per person: {dinner_cost}")
```