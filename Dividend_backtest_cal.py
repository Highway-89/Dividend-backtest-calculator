import yfinance as yf

ticker = ""
user_input = 0
periods = 5
capitals = None



while True:
    try:
        ticker = input("Type your stock's symbols: ").upper().strip()
        if ticker == "":
            print("The ticker symbol cannot be blank")
            continue

        share_input = input("Amount of stocks own (press enter to skip): ")
        if share_input == "":
            user_input = 0
        else:
            user_input = int(share_input)

        periods = input("How many periods of dividend would you like to recall? (press enter to skip): ")
        if periods == "":
            periods = 5
        else:
            periods = int(periods)

        capitals_input = input("What is your average price of the stock? (press enter to skip): ")
        if capitals_input == "":
            capitals = None
        else :
            capitals = float(capitals_input)
        break
    except ValueError:
        print ("Invalid input. Please type in the whole number or correct stock symbols")


#exchange_ticker = yf.Ticker("THB=X")
#usd_to_thb = exchange_ticker.history(period="1d")['Closed;'].iloc[-1]

#currency_symbol = "$"
#conversion_multiplier = 1.0
#is_Thai_stock = False

#if ".BK" in ticker:
#    currency_symbol = "B"
#    is_Thai_stock = True
#else:
#    try:
#        exchange_ticker = yf.Ticker("THB=X")
#        usd_to_thb = exchange_ticker.history(period="1d")["Closed"].iloc[-1]
#    except Exception:
#        usd_to_thb = 35.0

stock_data = yf.Ticker(ticker)
dividends = stock_data.dividends
annual_data = dividends.groupby(dividends.index.year).sum()
recent_dividends = annual_data.tail(periods)
total_dividends = int(recent_dividends.sum())
#history = ticker.history(period = "max")
#annual_closing = history["Close"].groupby(history.index.year).last()
stock_price = stock_data.fast_info["last_price"]
value = stock_price * user_input

if capitals is not None:
    avg_capital = user_input * capitals
    capital_gain = value - avg_capital
    total_receive = user_input * total_dividends
    total_gain = total_receive + capital_gain
    print("--------Results--------")
    print(f"Your total dividends received is {total_receive:,.2f}")
    print(f"The Current value is {value:,.2f}")
    print(f"Your capitals gain (lose) is {capital_gain:,.2f}")
    print(f"Your break even percentage is {(total_gain / avg_capital) * 100:.2f} %")
    print(f"Your total gain(loss) is {total_gain:,.2f}")
else:
    print("--------------------------------")
    print("Skip calculating invest capital.")


print("--------Dividends back test--------")
print(recent_dividends)
#print(annual_data)
print(f"Total dividends in the past {periods} years is {total_dividends}")
#div_yield = (total_receive / value) * 100
print(f"Current stock price is {stock_price:,.2f}")
#print(f"Your total yield is {div_yield:.,2f}")
#dividend_yield =

#if is_Thai_stock:
#    pass
#else:
#    print(f"Amount in THB is {total_dividends * usd_to_thb:.2f}")
