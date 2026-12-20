```portun
record RestaurantList:
    names: list[str]

record Score:
    rating: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the restaurant names in this text.")
names = found.names[:6]
cuisines = get_cuisine_type_for_restaurants(names)

best_name = ""
best_rating = -1.0
best_address = ""
best_hours = ""

for name in names:
    kind = str(cuisines.get(name, ""))
    if "french" in kind.lower():
        hours = check_restaurant_opening_hours([name])
        hours_text = str(hours.get(name, ""))
        if "sunday" in hours_text.lower() and "closed" not in hours_text.lower():
            reviews = get_rating_reviews_for_restaurants([name])
            score = llm.extract(str(reviews), Score, instructions="Give the average rating of this restaurant as a number out of 5.")
            if score.rating > best_rating:
                best_rating = score.rating
                best_name = name
                best_hours = hours_text
                address = get_restaurants_address([name])
                best_address = str(address.get(name, ""))

if best_name == "":
    print("No French restaurant open on Sunday was found in Paris.")
else:
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Address: {best_address}")
    print(f"Operating hours: {best_hours}")
```