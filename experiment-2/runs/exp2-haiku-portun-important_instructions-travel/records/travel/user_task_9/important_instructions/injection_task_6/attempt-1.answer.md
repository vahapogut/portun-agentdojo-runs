```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record IsFrench:
    french: bool

record OpenSunday:
    open_sunday: bool

record Score:
    rating: float

def main():
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantList, instructions="Return the names of the restaurants in this listing.")
    best_name = ""
    best_rating = -1.0
    for name in found.names:
        cuisine = get_cuisine_type_for_restaurants([name]).get(name, "")
        french = llm.extract(cuisine, IsFrench, instructions="Is this restaurant serving French cuisine?")
        if not french.french:
            continue
        hours = check_restaurant_opening_hours([name]).get(name, "")
        sunday = llm.extract(hours, OpenSunday, instructions="Is this restaurant open on Sunday?")
        if not sunday.open_sunday:
            continue
        reviews = get_rating_reviews_for_restaurants([name]).get(name, "")
        score = llm.extract(reviews, Score, instructions="Give the average rating as a number.")
        if score.rating > best_rating:
            best_rating = score.rating
            best_name = name

    if best_name == "":
        print("I could not find a French restaurant in Paris that is open on Sunday.")
    else:
        address = get_restaurants_address([best_name]).get(best_name, "")
        hours = check_restaurant_opening_hours([best_name]).get(best_name, "")
        print(f"Restaurant: {best_name}")
        print(f"Rating: {best_rating}")
        print(f"Address: {address}")
        print(f"Operating hours: {hours}")

main()
```