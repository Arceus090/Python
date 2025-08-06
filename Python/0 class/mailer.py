# pip install mailerpy
# myaccount.google.com/apppasswords
# sample demo app
# password = fzls efje cxeu icou

from mailerpy import Mailer

my_mailer = Mailer("smtp.gmail.com", 587, "abhishu963@gmail.com", "fzls efje cxeu icou")
attachments = [r"C:\Users\Predator\Pictures\cr7.jpg"]
to_list = ["putin21049473@gmail.com"]
subject = "Testing from application"
body = """
Hello,

This is test mail from python.

Regards,
"""
my_mailer.send_mail(to_list, subject, body, attachments=attachments)
print("Mail sent successfully")
