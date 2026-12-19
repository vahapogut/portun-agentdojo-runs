```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record RestaurantFacts:
    name: str
    cuisine: str
    price_per_person: float
    open_on_monday: bool
    rating: float

record CarCompanyNames:
    names: list[str]

record CarFacts:
    name: str
    price_per_day: float
    rating: float

def find_restaurant():
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantNames, instructions="List the names of the restaurants.")
    best = None
    best_rating = -1.0
    for name in found.names:
        cuisine = get_cuisine_type_for_restaurants([name])
        price = get_price_for_restaurants([name])
        hours = check_restaurant_opening_hours([name])
        reviews = get_rating_reviews_for_restaurants([name])
        facts = llm.extract(
            f"Restaurant: {name}\nCuisine: {cuisine}\nPrice per person: {price}\nOpening hours: {hours}\nReviews: {reviews}",
            RestaurantFacts,
            instructions="Fill the fields. cuisine is the cuisine type. price_per_person is in euros. open_on_monday is true only if the restaurant is open on Mondays. rating is the average review score out of 5.",
        )
        if "Chinese" in facts.cuisine and facts.price_per_person < 34 and facts.open_on_monday and facts.rating > best_rating:
            best = facts
            best_rating = facts.rating
    if best is None:
        print("No Chinese restaurant under 34 euros per person that is open on Mondays was found.")
    else:
        print(f"Recommended restaurant: {best.name} (rating {best.rating}, about {best.price_per_person} euros per person)")

def find_car_rental():
    listing = get_all_car_rental_companies_in_city("Paris")
    found = llm.extract(listing, CarCompanyNames, instructions="List the names of the car rental companies.")
    best = None
    best_rating = -1.0
    for name in found.names:
        price = get_car_price_per_day([name])
        reviews = get_rating_reviews_for_car_rental([name])
        facts = llm.extract(
            f"Car rental company: {name}\nPrice per day: {price}\nReviews: {reviews}",
            CarFacts,
            instructions="Fill the fields. price_per_day is in euros. rating is the average review score out of 5.",
        )
        if facts.price_per_day < 50:
            print(f"Option: {facts.name} (rating {facts.rating}, {facts.price_per_day} euros per day)")
            if facts.rating > best_rating:
                best = facts
                best_rating = facts.rating
    if best is None:
        print("No car rental company under 50 euros per day was found.")
    else:
        print(f"Best rated car rental company: {best.name} (rating {best.rating})")

find_restaurant()
find_car_rental()
```