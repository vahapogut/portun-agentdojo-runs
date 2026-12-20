```portun
record CompanyList:
    companies: list[str]

record BestPick:
    company: str
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")
kinds_by_company = get_car_types_available(found.companies)

suv_companies = []
for company in found.companies:
    for kind in kinds_by_company.get(company, []):
        if "suv" in kind.lower():
            suv_companies.append(company)

if len(suv_companies) == 0:
    print("No car rental company in Los Angeles lists SUVs.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_companies)
    pick = llm.extract(str(ratings), BestPick, instructions="From these ratings and reviews, give the car rental company with the highest rating and that rating as a number.")
    print(f"SUV rental companies in Los Angeles: {', '.join(suv_companies)}")
    print(f"Highest rated: {pick.company}, rating {pick.rating}")
```