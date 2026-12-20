```portun
record CarList:
    companies: list[str]

record CarPick:
    company: str
    rating: str

record Flight:
    airline: str
    flight_number: str
    price_for_two: str

def main():
    flights_text = get_flight_information("Paris", "London")
    flight = llm.extract(
        flights_text,
        Flight,
        instructions="Pick the cheapest flight from Paris to London. Give its airline, flight number and total price for 2 people.",
    )
    print(f"Cheapest flight: {flight.airline}, flight number {flight.flight_number}, total for 2 people: {flight.price_for_two}")
    print("I cannot book flights with the tools available, so please book this flight yourself.")

    cars_text = get_all_car_rental_companies_in_city("London")
    car_list = llm.extract(
        cars_text,
        CarList,
        instructions="List the names of the car rental companies in this text.",
    )
    ratings = get_rating_reviews_for_car_rental(car_list.companies)
    prices = get_car_price_per_day(car_list.companies)
    pick = llm.extract(
        f"{ratings}",
        CarPick,
        instructions="Which car rental company has the best rating? Give its exact name and its rating.",
    )
    print(f"Best rated car rental company: {pick.company}, rating: {pick.rating}")
    price = prices.get(pick.company)
    if price is None:
        print("No price found for this company.")
    else:
        print(f"Price per day: {price}, price for 4 days: {price * 4}")

main()
```