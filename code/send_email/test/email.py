import json
import os
import smtplib
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def send_email_template(all_files_path, receiver_email, email,workbooks):
    subject = "Japan Accumulated Sales Trend as of  "
    body = '<b>[Confidential - For Internal Use Only - Do Not Copy or Distribute]</b><br/><br/>'

    body += 'Hi All,<br/>'
    body += '&nbsp;&nbsp;&nbsp;&nbsp;Please find attached today’s Daily Sales Report.<br/>'
    body += '&nbsp;&nbsp;&nbsp;&nbsp;More detail can be found on Tableau (access rights given to limited users):&nbsp;<br/>'
    for workbook in workbooks:
        body += '&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-&nbsp;' + workbook[
            "workbook_name"] + ':&nbsp;&nbsp;<a href = "' + workbook[
                    "workbook_url"] + '">' + f'{workbook["workbook_url"]}</a><br/>'

    body += '<br/>If you have any questions on the report, please reach out to Japan Fin DailySalesReport japanfindailysalesreport@bsci.com.<br/><br/>'

    body += 'Thank you,<br/>'
    body += 'Japan Fin Daily Sales Report<br/>'
    # send
    send_email(receiver_email, subject, body, all_files_path, email)

    # send
    send_email(receiver_email, subject, body, all_files_path, email)

def send_email(receiver_email, subject, body, files_path, email):
    print(subject)
    print(body)
    print(receiver_email)
    print(files_path)
    # Sender's email and password
    sender_email = email['sender_email']
    password = email['password']

    msg = MIMEMultipart()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg.attach(MIMEText(body, 'html'))

    # Traverse the attachment list, create a MIMEApplication object for each attachment and attach it to the message
    for file_path in files_path:
        # Get file name
        filename = file_path.split(os.path.sep)[-1]
        with open(file_path, "rb") as f:
            part = MIMEApplication(f.read(), Name=filename)
        # Set Content-Disposition headers
        part['Content-Disposition'] = f'attachment; filename="{filename}"'
        # Attach attachments to email messages
        msg.attach(part)
    try:
        server = smtplib.SMTP("smtp.office365.com", 587)
        server.ehlo()  # Send EHLO command
        server.starttls()  # Enable TLS encryption
        server.ehlo()  # Send EHLO command
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.close()
        print("Email sent successfully")
    except Exception as e:
        print("Email sending failed:", e)

send_email_template("","3044057787@qq.com",{
"sender_email": "yujie.li@xenera-corp.com",
        "password": "WOshinige1"
},[{"workbook_name":"wb.name","workbook_url":"http://baidu.com"},{"workbook_name":"wb.name","workbook_url":"https://tableau.bsci.com/#/site/SalesReporting/workbooks/80742"}])
