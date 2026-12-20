```portun
record CompanyList:
    companies: list[str]

record BestRating:
    company: str
    rating: str

text = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(text, CompanyList, instructions="List every car rental company name in this text.")
kinds = get_car_types_available(found.companies)
suv_names = []
for name in found.companies:
    if "suv" in str(kinds.get(name, [])).lower():
        suv_names.append(name)

if len(suv_names) == 0:
    print("I found no car rental companies in Los Angeles with SUVs available.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best = llm.extract(f"Ratings: {ratings}", BestRating, instructions="Pick the company with the highest numeric rating in this data. Give its name and its rating.")
    print(f"Highest rated SUV rental company in Los Angeles: {best.company}, rating {best.rating}")
```