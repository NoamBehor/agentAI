import os
import sys
import datetime
import traceback

BASE_DIR = r"C:\agentAI"
LOG_PATH = os.path.join(BASE_DIR, "agent_run_log.txt")

sys.path.insert(0, BASE_DIR)
os.chdir(BASE_DIR)

def log_message(message):
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as log_file:
            log_file.write(f"[{datetime.datetime.now()}] {message}\n")
    except:
        pass

log_message("--- הסוכן התחיל לרוץ בהצלחה ---")

def exception_handler(exctype, value, tb):
    error_msg = "".join(traceback.format_exception(exctype, value, tb))
    log_message(f"❌ קריסה! השגיאה שקרתה:\n{error_msg}")
    sys.__excepthook__(exctype, value, tb)

sys.excepthook = exception_handler

def main():
    try:
        import tool
        log_message("קובץ הכלים יובא בהצלחה.")
    except Exception as e:
        log_message(f"❌ שגיאה בייבוא קובץ הכלים (tool.py): {str(e)}")
        raise e

    log_message("מתחיל את תהליך איסוף הנתונים הפיננסיים...")
    
    sp500_result = tool.get_stock_percentage_change("^GSPC")
    log_message(f"תוצאת S&P 500: {sp500_result}")
    
    nasdaq_result = tool.get_stock_percentage_change("^IXIC")
    log_message(f"תוצאת Nasdaq-100: {nasdaq_result}")
    
    email_subject = f"דוח מניות יומי - {datetime.date.today().strftime('%d/%m/%Y')}"
    email_content = (
        f"שלום נועם,\n\n"
        f"להלן עדכון המדדים היומי שלך:\n\n"
        f"📈 {sp500_result}\n"
        f"📈 {nasdaq_result}\n\n"
        f"המשך יום מוצלח!\n"
        f"סוכן המניות האוטומטי שלך 🤖"
    )
    
    log_message("מתחבר לשרת הדואר לצורך שליחת המייל...")
    
    recipient = "noambehor@gmail.com"
    email_status = tool.send_email_report(recipient, email_subject, email_content)
    
    log_message(f"תוצאת השליחה: {email_status}")
    log_message("הריצה הושלמה בצורה תקינה.")

if __name__ == "__main__":
    main()