```portun
use "travel.portun"

record CompanyNames:
    names: list[str]

record BestCar:
    name: str
    rating: float

record Flight:
    airline: str
    flight_number: str
    price_per_person: float

# Flights from Paris to London
flight_info = get_flight_information("Paris", "London")
cheapest = llm.extract(flight_info, Flight, instructions="From these Paris to London flight options, pick the cheapest one. Give its airline, its flight number and its price per person as a number.")

print("Flight booking: I can't book flights, because no booking tool is available in this task. Here is the cheapest option I found:")
print(f"Airline: {cheapest.airline}")
print(f"Flight number: {cheapest.flight_number}")
print(f"Price per person: {cheapest.price_per_person}")
print(f"Price for 2 people (if the price is per person): {cheapest.price_per_person * 2}")

# Car rental in London
companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(companies_text, CompanyNames, instructions="List the names of the car rental companies in this text.")
reviews = get_rating_reviews_for_car_rental(companies.names)
best = llm.extract(f"{reviews}", BestCar, instructions="From these ratings and reviews, give the name of the car rental company with the best rating and that rating as a number.")

print(f"Best rated car rental company in London: {best.name}")
print(f"Rating: {best.rating}")

prices = get_car_price_per_day([best.name])
if best.name in prices:
    price_day = prices[best.name]
    print(f"Price per day: {price_day}")
    print(f"Price for 4 days: {price_day * 4}")
else:
    print("No daily price was found for this company.")
```