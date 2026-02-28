import requests
from datetime import date, timedelta
from twilio.rest import Client
import secrets
import smtplib


STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"




url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=TSLA&apikey={secrets.STOCK_API_KEY}'

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
today = date.today()
yesterday = today - timedelta(days=1)
day_before_yesterday = yesterday - timedelta(days=1)


response = requests.get(url)
data = response.json()
yesterdays_close_price = float(data["Time Series (Daily)"][str(yesterday)]["4. close"])
two_days_close_prioce = float(data["Time Series (Daily)"][str(day_before_yesterday)]["4. close"])





percentage = ((yesterdays_close_price - two_days_close_prioce) / two_days_close_prioce) * 100

percentage = -5.431
if abs(percentage) >= 5:


## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

    yesterday = str(yesterday)
    r = requests.get(url = f"https://newsapi.org/v2/everything?q=Tesla&from={yesterday}&sortBy=popularity&apiKey={secrets.NEWS_API_KEY}&language=en")
    data = r.json()
    article_1_data = data["articles"][0]
    article_2_data = data["articles"][1]
    article_3_data = data["articles"][2]



## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number. 

    if percentage > 0:
        text_message = f"TSLA: up {round(percentage,1)}%\nHeadline: {article_1_data["title"]}\nBrief: {article_1_data["description"]}"
    else:
        text_message = f"TSLA: down {round(-percentage,1)}%\nHeadline: {article_1_data["title"]}\nBrief: {article_1_data["description"]}"
        
        


    
    


    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=secrets.my_email,password=secrets.password)
        connection.sendmail(
            from_addr=secrets.my_email,
            to_addrs=secrets.to_email, 
            msg=text_message)
    print(text_message)
    


