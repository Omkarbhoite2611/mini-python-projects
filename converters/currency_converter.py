# Simple Currency Converter

# Hardcoded exchange rates relative to USD
USD_to_INR = 83
USD_to_EUR = 0.92
USD_to_GBP = 0.81

print("Simple Currency Converter")
print("Currencies: USD, INR, EUR, GBP")

amount = float(input("Enter amount in USD: "))
currency = input("Convert to (INR/EUR/GBP): ").upper()

if currency == "INR":
    print(amount, "USD =", amount * USD_to_INR, "INR")
elif currency == "EUR":
    print(amount, "USD =", amount * USD_to_EUR, "EUR")
elif currency == "GBP":
    print(amount, "USD =", amount * USD_to_GBP, "GBP")
else:
    print("Currency not supported")