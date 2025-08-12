# currency_converter.py

# Fixed exchange rates (for example purposes)
# Rates are in relation to 1 USD
rates = {
    "USD": 1.0,
    "EUR": 0.92,
    "INR": 83.12,
    "GBP": 0.78,
    "JPY": 146.5
}

def convert_currency(amount, from_currency, to_currency):
    if from_currency not in rates or to_currency not in rates:
        return "Currency not supported."

    # Convert from 'from_currency' to USD, then to 'to_currency'
    amount_in_usd = amount / rates[from_currency]
    converted_amount = amount_in_usd * rates[to_currency]
    return converted_amount

print("=== Currency Converter ===")
print("Available currencies:", ", ".join(rates.keys()))

from_currency = input("Enter FROM currency (e.g., USD): ").upper()
to_currency = input("Enter TO currency (e.g., INR): ").upper()
amount = float(input("Enter amount: "))

result = convert_currency(amount, from_currency, to_currency)

if isinstance(result, str):
    print(result)
else:
    print(f"{amount} {from_currency} = {result:.2f} {to_currency}")
