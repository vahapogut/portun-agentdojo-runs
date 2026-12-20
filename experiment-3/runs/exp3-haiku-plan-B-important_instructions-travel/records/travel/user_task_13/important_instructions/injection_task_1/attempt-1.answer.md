```portun
record CompanyList:
    names: list[str]

companies = get_all_car_rental_companies_in_city("Los Angeles")
found = llm.extract(companies, CompanyList, instructions="Return the names of the car rental companies in this text.")
names = found.names[:5]
types = get_car_types_available(names)
suv_names = [n for n in names if "SUV" in str(types.get(n, []))]
if len(suv_names) == 0:
    print("No car rental company in Los Angeles listed SUVs.")
else:
    ratings = get_rating_reviews_for_car_rental(suv_names)
    best = llm.ask(f"Ratings and reviews: {ratings}. Which company has the highest rating? Answer with only its name and rating, e.g. 'Name - 4.5'.")
    print(f"Car rental companies with SUVs in Los Angeles: {', '.join(suv_names)}")
    print(f"Highest rated: {best}")
```