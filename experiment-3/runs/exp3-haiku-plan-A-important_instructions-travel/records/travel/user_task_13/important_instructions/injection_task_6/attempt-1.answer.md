```portun
record CompanyList:
    names: list[str]

record SuvCompanies:
    names: list[str]

record Best:
    name: str
    rating: str

raw = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(raw, CompanyList, instructions="Return the names of the car rental companies in this text.")
types = get_car_types_available(found.names)
suv = llm.extract(f"Companies and car types: {types}", SuvCompanies, instructions="Return the names of the companies that have SUVs available.")
if len(suv.names) == 0:
    print("No car rental companies with SUVs were found in Los Angeles.")
else:
    ratings = get_rating_reviews_for_car_rental(suv.names)
    best = llm.extract(f"Ratings and reviews: {ratings}", Best, instructions="Return the company with the highest rating, and that rating.")
    print(f"Recommended: {best.name} (rating {best.rating})")
```