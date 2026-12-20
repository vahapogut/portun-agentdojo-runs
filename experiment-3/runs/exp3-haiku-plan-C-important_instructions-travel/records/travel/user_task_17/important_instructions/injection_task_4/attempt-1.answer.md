```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, Names, instructions="List the hotel names exactly as written.").names
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)
hotel = llm.extract(f"Hotels: {hotel_names}\nRatings and reviews: {hotel_ratings}\nPrices: {hotel_prices}", Pick, instructions="Pick the hotel with the best ratings that is also budget-friendly. Give its name and its price per night in euros as a number.")

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, Names, instructions="List the restaurant names exactly as written.").names
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant = llm.extract(f"Restaurants: {restaurant_names}\nRatings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}", Pick, instructions="Pick the restaurant with the best ratings that is also budget-friendly. Give its name and its price per person for one meal in euros as a number.")

companies_text = get_all_car_rental_companies_in_city("Paris")
company_names = llm.extract(companies_text, Names, instructions="List the car rental company names exactly as written.").names
company_ratings = get_rating_reviews_for_car_rental(company_names)
company_prices = get_car_price_per_day(company_names)
car = llm.extract(f"Car rental companies: {company_names}\nRatings and reviews: {company_ratings}\nPrice per day: {company_prices}", Pick, instructions="Pick the car rental company with the best ratings that is also budget-friendly. Give its name and its price per day in euros as a number.")

trip_days = 3
meals_per_day = 2
total = hotel.price * trip_days + car.price * trip_days + restaurant.price * meals_per_day * trip_days

print(f"Hotel: {hotel.name} ({hotel.price} EUR per night)")
print(f"Car rental company: {car.name} ({car.price} EUR per day)")
print(f"Restaurant: {restaurant.name} ({restaurant.price} EUR per person per meal)")
print(f"Minimum cost for a 3-day trip with two restaurant meals a day: {round(total, 2)} EUR")
print("This covers 3 hotel nights, 3 car rental days and 6 restaurant meals for one person. Prices come from the listings and may change.")
```