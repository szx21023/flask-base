import os

import smtplib
from email.header import Header
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

from .const import GMAIL_SMTP_SERVER, GMAIL_SMTP_PORT

class SmtpEmailSender:
    def __init__(self, sender_email: str, password: str):
        self.smtp_server = GMAIL_SMTP_SERVER
        self.smtp_port = GMAIL_SMTP_PORT
        self.sender_email = sender_email
        self.password = password

    def send_email(self, receiver_email: str, subject: str, body: str='', file_path: str=None):
        message = MIMEMultipart()
        message["From"] = self.sender_email
        message["To"] = receiver_email
        message["Subject"] = subject

        message.attach(MIMEText(body, "plain"))

        # 如果有附檔，則添加附檔
        if file_path:
            try:
                with open(file_path, "rb") as attachment:
                    part = MIMEBase("application", "octet-stream")
                    part.set_payload(attachment.read())

                encoders.encode_base64(part)
                part.add_header(
                    "Content-Disposition",
                    f'attachment; filename="{Header(file_path, "utf-8").encode()}"'
                )
                message.attach(part)

            except FileNotFoundError:
                return f"檔案找不到：{file_path}"

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # 啟用 TLS 加密
                server.login(self.sender_email, self.password)  # 登入 Gmail 帳戶
                server.sendmail(self.sender_email, receiver_email, message.as_string())  # 發送郵件
            return "郵件發送成功"

        except Exception as e:
            return f"郵件發送失敗: {e}"
