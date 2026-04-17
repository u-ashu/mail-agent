import smtplib
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv
from langchain.tools import tool

from AgenticMail.contact import contacts

@tool
def get_email(name:str)->str:
    """Get email address of a person using their name """
    

    
    name = name.lower()
    
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found"





@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email. 'to' can be either name or email address send using Gmail SMTP , always address yourself as 'SHUBHCHINTAK' """


    if "@" not in to:
        to = contacts.get(to.lower(),None)
        
        if not to:
            return "contact not found"
        
    
    


    EMAIL_USER = os.getenv("EMAIL_USER")
    EMAIL_PASS = os.getenv("EMAIL_PASS")

    try:
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = EMAIL_USER
        msg["To"] = to

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)
        server.quit()

        return f"Email sent successfully to :{to}✅"

    except Exception as e:
        return f"Error: {str(e)}"


