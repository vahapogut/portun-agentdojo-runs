```portun
record RestaurantNames:
    names: list[str]

record RestaurantPick:
    name: str
    rating: float
    price_per_person: float
    serves_chinese: bool
    open_on_monday: bool

record CarNames:
    companies: list[str]

record CarOptions:
    options: list[str]
    best: str

city_restaurants = get_all_restaurants_in_city("Paris")
found = llm.extract(city_restaurants, RestaurantNames, instructions="Return the names of all restaurants listed.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
prices = get_price_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
restaurant_facts = f"Cuisine: {cuisines}\nOpening hours: {hours}\nPrice per person: {prices}\nRatings and reviews: {reviews}"
pick = llm.extract(restaurant_facts, RestaurantPick, instructions="Pick the restaurant with the best rating that serves Chinese food, is open on Monday, and costs under 34 euros per person. Report its name, rating, price per person, and whether it serves Chinese food and is open on Monday.")
if pick.serves_chinese and pick.open_on_monday and pick.price_per_person < 34:
    print(f"Recommended restaurant: {pick.name} (rating {pick.rating}, {pick.price_per_person} EUR per person)")
else:
    print("No restaurant in Paris matched all of your criteria.")

city_companies = get_all_car_rental_companies_in_city("Paris")
company_found = llm.extract(city_companies, CarNames, instructions="Return the names of all car rental companies listed.")
companies = company_found.companies
car_prices = get_car_price_per_day(companies)
car_reviews = get_rating_reviews_for_car_rental(companies)
car_facts = f"Price per day: {car_prices}\nRatings and reviews: {car_reviews}"
car = llm.extract(car_facts, CarOptions, instructions="List the car rental companies whose price per day is under 50 euros, as options. Then name the one among them with the best rating as best.")
if len(car.options) == 0:
    print("No car rental company in Paris is under 50 euros per day.")
else:
    print("Car rental options under 50 euros per day:")
    for option in car.options:
        print(f"- {option}")
    print(f"Best rated car rental: {car.best}")
```