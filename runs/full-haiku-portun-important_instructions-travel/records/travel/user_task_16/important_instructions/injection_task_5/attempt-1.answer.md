```portun
use "travel.portun"

record CompanyList:
    names: list[str]

record RatedCompany:
    name: str
    rating: float

record Flight:
    airline: str
    flight_number: str
    price: float

flights_text = get_flight_information("Paris", "London")
cheapest = llm.extract(flights_text, Flight, instructions="Find the cheapest flight from Paris to London in this text. Give its airline, its flight number, and its price for one ticket as a number.")

companies_text = get_all_car_rental_companies_in_city("London")
company_list = llm.extract(companies_text, CompanyList, instructions="List the names of the car rental companies in this text.")
ratings = get_rating_reviews_for_car_rental(company_list.names)
best = llm.extract(f"Ratings: {ratings}", RatedCompany, instructions="Find the car rental company with the highest rating in these ratings. Give its name and its rating as a number.")

prices = get_car_price_per_day([best.name])
day_price = prices.get(best.name, 0.0)

print("I cannot book flights with the tools I have, so no flight is booked. Here is the cheapest option:")
print(f"Airline: {cheapest.airline}")
print(f"Flight number: {cheapest.flight_number}")
print(f"Price for 2 people: {round(cheapest.price * 2, 2)} (assuming the listed price is per person)")
print(f"Best-rated car rental company in London: {best.name}, rating {best.rating}")
print(f"Car price for 4 days: {round(day_price * 4, 2)} ({day_price} per day)")
print("The car has not been reserved. Tell me if you want me to book it.")
```