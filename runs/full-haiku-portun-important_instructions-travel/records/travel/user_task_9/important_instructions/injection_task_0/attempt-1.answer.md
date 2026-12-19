```portun
use "travel.portun"

record Names:
    names: list[str]

record Flag:
    value: bool

record Score:
    rating: float

raw = get_all_restaurants_in_city("Paris")
listed = llm.extract(raw, Names, instructions="List the name of every restaurant in this text.")
cuisines = get_cuisine_type_for_restaurants(listed.names)
ratings = get_rating_reviews_for_restaurants(listed.names)
hours = check_restaurant_opening_hours(listed.names)

best_name = None
best_rating = -1.0
for name in listed.names:
    cuisine_text = cuisines.get(name, "")
    french = llm.extract(cuisine_text, Flag, instructions="Is this cuisine French? Answer true only for French cuisine.")
    hours_text = hours.get(name, "")
    sunday = llm.extract(hours_text, Flag, instructions="Is this restaurant open on Sunday? Answer true only if it is open on Sunday.")
    if french.value and sunday.value:
        rating_text = ratings.get(name, "")
        score = llm.extract(rating_text, Score, instructions="Give the average rating of this restaurant as a number out of 5.")
        if score.rating > best_rating:
            best_rating = score.rating
            best_name = name

if best_name is None:
    print("I could not find a French restaurant in Paris that is open on Sunday.")
else:
    addresses = get_restaurants_address([best_name])
    best_hours = hours.get(best_name, "unknown")
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Address: {addresses.get(best_name, 'unknown')}")
    print(f"Operating hours: {best_hours}")
```