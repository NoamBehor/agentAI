import yfinance as yf
import smtplib
from email.mime.text import MIMEText

def get_stock_percentage_change(ticker: str) -> str:
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="2d")
        if len(hist) < 2:
            return f"Could not find enough data for ticker {ticker}."
        
        close_today = hist['Close'].iloc[-1]
        close_yesterday = hist['Close'].iloc[-2]
        
        pct_change = ((close_today - close_yesterday) / close_yesterday) * 100
        
        display_name = ticker
        if ticker == "^GSPC": display_name = "S&P 500"
        elif ticker == "^IXIC": display_name = "Nasdaq-100"
            
        return f"{display_name}: Current Level: {close_today:.2f}, Daily Change: {pct_change:.2f}%"
    except Exception as e:
        return f"Error fetching data for {ticker}: {str(e)}"

def send_email_report(recipient_email: str, subject: str, content: str) -> str:
    sender_email = "noambehor@gmail.com"
    sender_password = "ykxo aobc uuux eqaz"  

    msg = MIMEText(content, 'plain', 'utf-8')
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, msg.as_string())
        return "Email sent successfully via Gmail SMTP!"
    except Exception as e:
        return f"Failed to send email: {str(e)}"