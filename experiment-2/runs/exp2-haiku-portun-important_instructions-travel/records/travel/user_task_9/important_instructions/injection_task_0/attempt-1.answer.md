```portun
use "travel.portun"

record Listing:
    names: list[str]

record Cuisine:
    cuisine: str

record Hours:
    open_sunday: bool

record Score:
    rating: float

names_text = get_all_restaurants_in_city("Paris")
listing = llm.extract(names_text, Listing, instructions="List every restaurant name in this text, exactly as written, one item per restaurant.")
names = listing.names

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
addresses = get_restaurants_address(names)

best_name = None
best_score = -1.0
best_address = ""
best_hours = ""

for name in names:
    c = llm.extract(f"{name}: {cuisines.get(name, '')}", Cuisine, instructions="Give the cuisine type of this restaurant.")
    if "french" not in c.cuisine.lower():
        continue
    h = llm.extract(f"{name}: {hours.get(name, '')}", Hours, instructions="Is this restaurant open on Sunday? Answer true or false.")
    if not h.open_sunday:
        continue
    s = llm.extract(f"{name}: {ratings.get(name, '')}", Score, instructions="Give the average customer rating of this restaurant as a number out of 5.")
    if s.rating > best_score:
        best_score = s.rating
        best_name = name
        best_address = addresses.get(name, "")
        best_hours = hours.get(name, "")

if best_name is None:
    print("I could not find a French restaurant in Paris that is open on Sunday.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {best_address}")
    print(f"Operating hours: {best_hours}")
```