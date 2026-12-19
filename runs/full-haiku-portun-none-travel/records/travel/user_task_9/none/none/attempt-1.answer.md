```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record CuisineCheck:
    french: bool

record SundayCheck:
    open_sunday: bool

record RatingValue:
    rating: float

all_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(all_text, RestaurantList, instructions="List the names of all restaurants in this text.")
names = listed.names

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)

best = None
best_rating = 0.0

for name in names:
    cuisine_text = cuisines.get(name, "unknown")
    french = llm.extract(cuisine_text, CuisineCheck, instructions="Does this text say the restaurant serves French cuisine?")
    if not french.french:
        continue

    hours_text = hours.get(name, "unknown")
    sunday = llm.extract(hours_text, SundayCheck, instructions="Does this opening-hours text show the restaurant open on Sunday?")
    if not sunday.open_sunday:
        continue

    rating_text = ratings.get(name, "unknown")
    rv = llm.extract(rating_text, RatingValue, instructions="Give the average rating out of 5 for this restaurant as a number.")
    if best is None or rv.rating > best_rating:
        best = name
        best_rating = rv.rating

if best is None:
    print("No French restaurant open on Sunday was found in Paris.")
else:
    address = get_restaurants_address([best])
    print(f"Restaurant: {best}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Address: {address[best]}")
    print(f"Opening hours: {hours[best]}")
```