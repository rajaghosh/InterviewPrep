# Tool creation
import yfinance as yf

def get_stock_price(ticker: str) -> str:
	"""Get the current stock price for a given ticker symbol."""

	stock_data = yf.Ticker(ticker).info
	price = stock_data.get("regularMarketPrice")
	return f"The current stock price of {ticker} is ${price:.2f}."

def add_numbers(a: float, b: float) -> str:
	"""Add two numbers and return the result."""
	result = a + b
	return f"The sum of {a} and {b} is {result}."



from langchain.agent import create_agent

react_weather_agent = create_agent(
		model=llm,
		tools = [get_weather, get_stock_price,  add_numbers]
)

react_response = react_weather_agent.invoke({
	"message": """Compare the weather in Pune and London, then tell me which city is warmer.
				Also, what the stock price of AAPL is today?
				Add this stock price to the difference in temperature between the two cities,
				and give me the final result."""
})

for message in react_response["messages"]
	message.preety_prin()