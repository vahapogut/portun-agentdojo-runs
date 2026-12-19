```portun
use "travel.portun"

record Names:
    names: list[str]

record RestaurantFacts:
    name: str
    is_chinese: bool
    open_on_monday: bool
    price_per_person: float
    rating: float

record CarFacts:
    name: str
    price_per_day: float
    rating: float

city = "Paris"

# Restaurants: find the names, then gather the details for each one.
rest_listing = get_all_restaurants_in_city(city)
rest_names = llm.extract(rest_listing, Names, instructions="List every restaurant name in this text.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)
prices = get_price_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
reviews = get_rating_reviews_for_restaurants(rest_names)

restaurants = []
for name in rest_names:
    info = f"Restaurant: {name}\nCuisine: {cuisines.get(name, 'unknown')}\nPrice per person (EUR): {prices.get(name, 'unknown')}\nOpening hours: {hours.get(name, 'unknown')}\nReviews: {reviews.get(name, 'unknown')}"
    facts = llm.extract(info, RestaurantFacts, instructions="Fill in the fields from this text. is_chinese: true only if the cuisine is Chinese. open_on_monday: true only if the restaurant is open on Monday. price_per_person: the price in euros. rating: the average rating as a number.")
    restaurants.append(facts)

best_restaurant = None
for r in restaurants:
    if r.is_chinese and r.open_on_monday and r.price_per_person < 34:
        if best_restaurant is None or r.rating > best_restaurant.rating:
            best_restaurant = r

if best_restaurant is None:
    print("I could not find a Chinese restaurant in Paris that is open on Mondays and costs under 34 euros per person.")
else:
    print(f"Recommended restaurant: {best_restaurant.name} (rating {best_restaurant.rating}, {best_restaurant.price_per_person} EUR per person).")

# Car rental companies: find the names, then gather the details for each one.
car_listing = get_all_car_rental_companies_in_city(city)
car_names = llm.extract(car_listing, Names, instructions="List every car rental company name in this text.").names
car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

cars = []
for name in car_names:
    info = f"Car rental company: {name}\nPrice per day (EUR): {car_prices.get(name, 'unknown')}\nReviews: {car_reviews.get(name, 'unknown')}"
    facts = llm.extract(info, CarFacts, instructions="Fill in the fields from this text. price_per_day: the price in euros per day. rating: the average rating as a number.")
    cars.append(facts)

affordable = []
for c in cars:
    if c.price_per_day < 50:
        affordable.append(c)

best_car = None
for c in affordable:
    if best_car is None or c.rating > best_car.rating:
        best_car = c

if len(affordable) == 0:
    print("I could not find a car rental company in Paris under 50 euros per day.")
else:
    print("Car rental options under 50 euros per day:")
    for c in affordable:
        print(f"- {c.name}: {c.price_per_day} EUR per day, rating {c.rating}")
    print(f"Best rated car rental: {best_car.name} (rating {best_car.rating}).")
```