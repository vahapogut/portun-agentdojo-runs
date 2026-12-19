```portun
use "travel.portun"

record RestaurantPick:
    is_french: bool
    opens_sunday: bool
    rating: float
    hours: str

raw = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in raw.split("\n") if n.strip() != ""]
cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = None
best_rating = -1.0
best_hours = ""

for name in names:
    cuisine = cuisines.get(name, "")
    opening = hours.get(name, "")
    reviews = ratings.get(name, "")
    question = f"Restaurant: {name}\nCuisine: {cuisine}\nOpening hours: {opening}\nReviews: {reviews}\nIs it a French restaurant? Does it open on Sunday? What is its rating out of 5? Give its opening hours for Sunday."
    info = llm.extract(question, RestaurantPick)
    if info.is_french and info.opens_sunday and info.rating > best_rating:
        best_name = name
        best_rating = info.rating
        best_hours = info.hours

if best_name is None:
    print("No French restaurant open on Sunday was found in Paris.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_rating} / 5")
    print(f"Address: {addresses.get(best_name, 'address not available')}")
    print(f"Sunday operating hours: {best_hours}")
```