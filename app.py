from flask import Flask, render_template

from src.fund_data import FundData
from src.stock_portfolio import StockPortfolio

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/funds')
def funds():
    fund_data = FundData()
    candidate_data = fund_data.get_candidate_data()
    return render_template('funds.html', candidate_data=candidate_data)

@app.route('/stocks')
def stocks():
    stock_portfolio = StockPortfolio()
    stock_portfolio_data = stock_portfolio.get_portfolio_json()
    return render_template('stocks.html', stock_portfolio_data=stock_portfolio_data)

if __name__ == '__main__':
    app.run(debug=True)