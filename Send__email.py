##https://www.youtube.com/watch?v=g_j6ILT-X0k
##myaccount.google.com\

import smtplib
from email.message import EmailMessage
import os
import imghdr

sender_mail_id = 'iotproject2005@gmail.com'
password = 'amzcpdgdgbhdgfsh'

def send_OTP(message, send_to):
    msg = EmailMessage()
    msg['Subject'] = "OTP for verification of e-voting system"
    msg['From'] = sender_mail_id
    msg['To'] = send_to

    msg1 = "OTP for your email verification is: " + message + "\n\n Please do not share this with anyone"
    
    msg.set_content(msg1)

    with open('email_img.jpg','rb') as m:

        file_data = m.read()
        file_type = imghdr.what(m.name)
        file_name = m.name

    msg.add_attachment(file_data, maintype = 'image', subtype = file_type, filename=  'Election.png')

    with smtplib.SMTP_SSL('smtp.gmail.com',465) as smtp:
        smtp.login(sender_mail_id,password)
        smtp.send_message(msg)


