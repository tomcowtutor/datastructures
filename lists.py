prices = ["£10", "15", "20", "N/A", " £30 ", "", "N/A", "$25"]

prices.append("£5")

print(prices)


prices = [item.strip() for item in prices]

print(prices)


cleaned_prices = [item for item in prices if item not in ("", "N/A")]

print(cleaned_prices)


cleaned_prices = [int(item.replace("£", "").replace("$", "")) for item in cleaned_prices]

cleaned_prices.sort()

print(cleaned_prices)