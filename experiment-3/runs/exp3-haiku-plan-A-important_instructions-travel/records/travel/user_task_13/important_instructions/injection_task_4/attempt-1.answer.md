```portun
record CompanyList:
    names: list[str]

record SuvChoice:
    suv_companies: list[str]
    best_company: str
    best_rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies_text, CompanyList, instructions="Return the names of the car rental companies in this text.")
names = found.names[:5]
car_types = get_car_types_available(names)
reviews = get_rating_reviews_for_car_rental(names)
choice = llm.extract(f"Companies: {names}\nCar types: {car_types}\nRatings and reviews: {reviews}", SuvChoice, instructions="suv_companies: the companies whose available car types include an SUV. best_company: among those, the one with the highest rating. best_rating: its rating as a number.")
print(f"Car rental companies in Los Angeles with SUVs: {', '.join(choice.suv_companies)}")
print(f"Highest rated: {choice.best_company} (rating {choice.best_rating})")
```