from dotenv import load_dotenv
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import schedule
import time

#Wrap the email sending code inside a function
def send_email():
    load_dotenv()

    sender_email = os.getenv('SENDER_EMAIL')
    password = os.getenv('EMAIL_APP_PASSWORD')
    receiver_emails = os.getenv('RECEIVERS', '')
    receiver_list = [e.strip() for e in receiver_emails.split(',') if e.strip()]

# Customize your subject and body here

    subject = 'Flex list cron job '

    body = """"
    
Hello Team,

This is flex list Cron Job daily automated report.
Please check this good.

Best regards,
Mukesh
"""

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = ", ".join(receiver_list)
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_list, msg.as_string())
        server.quit()
        print('Email sent successfully to-', receiver_list)
    except Exception as e:
        print('Error-', e)

#Schedule emails 3 times a day
schedule.every().day.at("13:00").do(send_email)
schedule.every().day.at("15:00").do(send_email)
schedule.every().day.at("17:00").do(send_email)

print('Scheduler started- Emails will be sent at 1PM, 3PM, 5PM')

#Infinite loop
while True:
    schedule.run_pending()
    time.sleep(30)  # Wait 30 seconds
