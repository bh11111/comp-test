def mortgage_payment(principal, interest_rate, years):
    monthly_interest_rate = interest_rate / 1200
    months = years * 12
    monthly_payment = principal * (monthly_interest_rate * (1 + monthly_interest_rate) ** months) / ((1 + monthly_interest_rate) ** months - 1)
    return monthly_payment

print(mortgage_payment(100000, 5, 30))
