from flask import Flask
from flask import request
import datetime
from dateutil.relativedelta import *
import requests

app = Flask(__name__)

finnhub_authentication = {'token':'cmspnrhr01qpvcptdi70cmspnrhr01qpvcptdi7g'}
finnhub_base_url = 'https://finnhub.io/api/v1/'

@app.route('/company-profile')
def CompanyProfile():
    stock_ticker = request.args.get('stock_ticker')
    query_param = {'symbol':stock_ticker, **finnhub_authentication}
    url = finnhub_base_url + 'stock/profile2'
    r = requests.get(url, params = query_param)
    return r.json()

@app.route('/stock-summary')
def StockSummary():
    stock_ticker = request.args.get('stock_ticker')
    query_param = {'symbol':stock_ticker, **finnhub_authentication}
    url = finnhub_base_url + 'quote'
    r = requests.get(url, params = query_param)
    return r.json()

@app.route('/recommendation-trends')
def RecommendationTrends():
    stock_ticker = request.args.get('stock_ticker')
    query_param = {'symbol':stock_ticker, **finnhub_authentication}
    url = finnhub_base_url + 'stock/recommendation'
    r = requests.get(url, params = query_param)
    return r.json()[0]

@app.route('/polygon-chart-data')
def PolygonChartData():
    stock_ticker = request.args.get('stock_ticker')
    today = datetime.datetime.now()
    today_str = today.strftime('%Y-%m-%d')
    six_months_back = today+relativedelta(months=-6, days=-1)
    six_months_back_str = six_months_back.strftime('%Y-%m-%d')
    print(type(six_months_back))
    multiplier = 1
    timespan = 'day'
    query_param = {'adjusted':'true', 'sort':'asc', 'apiKey':'3T8plBAcR1czVNOjUrpE6GuGmGRzprQh'}
    url = f'https://api.polygon.io/v2/aggs/ticker/{stock_ticker}/range/{multiplier}/{timespan}/{six_months_back_str}/{today_str}'
    r = requests.get(url, params=query_param)
    return r.json()

@app.route('/latest-news')
def LatestNews():
    stock_ticker = request.args.get('stock_ticker')
    today = datetime.date.today().strftime('%Y-%m-%d')
    days_before = (datetime.date.today()-datetime.timedelta(days=30)).strftime('%Y-%m-%d')
    query_param = {'symbol':stock_ticker, 'from':days_before, 'to':today, **finnhub_authentication}
    url = finnhub_base_url + 'company-news'
    r = requests.get(url, params = query_param)
    return r.json()



if __name__ == '__main__':
    app.run(debug=True)

