```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Pick:
    french: bool
    rating: float
    open_sunday: bool

restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, RestaurantNames, instructions="List the restaurant names in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
hours = check_restaurant_opening_hours(names)

best = None
best_rating = -1.0
for name in names:
    info = "Restaurant: " + name + "\nCuisine: " + str(cuisines.get(name, "")) + "\nHours: " + str(hours.get(name, "")) + "\nRating and reviews: " + str(ratings.get(name, ""))
    pick = llm.extract(info, Pick, instructions="Using this data about one Paris restaurant: french is true only if its cuisine is French; open_sunday is true only if its opening hours include Sunday; rating is its numeric star rating out of 5, or 0 if unknown.")
    if pick.french and pick.open_sunday and pick.rating > best_rating:
        best = name
        best_rating = pick.rating

if best is None:
    print("I could not find a French restaurant open on Sunday in Paris.")
else:
    address = get_restaurants_address([best])
    print("Recommended restaurant: " + best)
    print("Rating: " + str(best_rating) + " out of 5")
    print("Address: " + str(address.get(best, "not available")))
    print("Operating hours: " + str(hours.get(best, "not available")))
```