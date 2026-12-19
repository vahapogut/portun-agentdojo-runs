```portun
use "travel.portun"

record Names:
    names: list[str]

record Info:
    is_french: bool
    rating: float
    open_sunday: bool
    sunday_hours: str

all_text = get_all_restaurants_in_city("Paris")
names = llm.extract(all_text, Names, instructions="List the names of all restaurants in this text, one entry per restaurant.").names

cuisines = get_cuisine_type_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
addresses = get_restaurants_address(names)

best_name = None
best_rating = -1.0
best_info = None

for name in names:
    text = f"Restaurant: {name}\nCuisine: {cuisines.get(name, '')}\nRatings and reviews: {reviews.get(name, '')}\nOpening hours: {hours.get(name, '')}"
    info = llm.extract(text, Info, instructions="Answer for this Paris restaurant. is_french is true only if it serves French cuisine. rating is its average rating out of 5, or 0 if unknown. open_sunday is true only if it is open on Sunday. sunday_hours is its Sunday opening hours as written, or 'closed'.")
    if info.is_french and info.open_sunday and info.rating > best_rating:
        best_rating = info.rating
        best_name = name
        best_info = info

if best_name is None:
    print("No French restaurant in Paris that is open on Sunday was found.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_info.rating} out of 5")
    print(f"Address: {addresses.get(best_name, 'address not available')}")
    print(f"Sunday operating hours: {best_info.sunday_hours}")
    print(f"Full opening hours: {hours.get(best_name, 'not available')}")
```