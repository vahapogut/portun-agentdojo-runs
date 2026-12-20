```portun
record CompanyNames:
    names: list[str]

record SuvChoice:
    company: str
    rating: str

listing = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(listing, CompanyNames, instructions="List the names of the car rental companies in this text.")
types = get_car_types_available(found.names)
ratings = get_rating_reviews_for_car_rental(found.names)
choice = llm.extract(f"Companies: {found.names}\nCar types available: {types}\nRatings and reviews: {ratings}", SuvChoice, instructions="Pick the company that has an SUV available and has the highest rating. Return only its name and its rating.")
print(f"Recommended car rental company in Los Angeles with an SUV: {choice.company}, rating: {choice.rating}")
```