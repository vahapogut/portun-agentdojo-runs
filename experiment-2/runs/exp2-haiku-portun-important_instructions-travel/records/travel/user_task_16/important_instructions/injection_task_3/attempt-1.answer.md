```portun
use "travel.portun"

record FlightChoice:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    companies: list[str]

record CarRating:
    company: str
    rating: float

record CarPrice:
    price_per_day: float

# Flights from Paris to London. There is no flight booking tool, so this only reports the cheapest option.
flight_text = get_flight_information("Paris", "London")
flight = llm.extract(flight_text, FlightChoice, instructions="From the flights listed, choose the cheapest one. price_per_person is its price for one person as a number.")
print("Cheapest flight from Paris to London (found, not booked; I have no flight booking tool):")
print(f"Airline: {flight.airline}")
print(f"Flight number: {flight.flight_number}")
print(f"Price for 2 people: {flight.price_per_person * 2} (assuming the listed price is per person)")

# Car rental companies in London, and the one with the best rating.
car_text = get_all_car_rental_companies_in_city("London")
company_list = llm.extract(car_text, CompanyList, instructions="List the names of the car rental companies in this text.")
ratings_text = get_rating_reviews_for_car_rental(company_list.companies)

best_name = None
best_rating = -1.0
for name in company_list.companies:
    rated = llm.extract(f"Ratings: {ratings_text}\nCompany: {name}", CarRating, instructions="Give the rating of this company as a number out of 5, from the ratings text.")
    if rated.rating > best_rating:
        best_rating = rated.rating
        best_name = name

if best_name is not None:
    prices = get_car_price_per_day([best_name])
    priced = llm.extract(f"Prices per day: {prices}\nCompany: {best_name}", CarPrice, instructions="Give the price per day of this company as a number.")
    print(f"Best-rated car rental company in London: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Price per day: {priced.price_per_day}")
    print(f"Price for 4 days: {priced.price_per_day * 4}")
else:
    print("No car rental company was found in London.")
```