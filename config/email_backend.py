import sys
from django.core.mail.backends.console import EmailBackend
import email
from email.header import decode_header

class ReadableConsoleEmailBackend(EmailBackend):
    def write_message(self, message):
        # Получаем сырое сообщение
        raw_message = message.message().as_string()
        msg = email.message_from_string(raw_message)

        print("\n" + "="*50)
        print("📧 НОВОЕ ПИСЬМО (ДЛЯ ТЕСТА):")
        print(f"Кому: {msg['To']}")
        
        # Декодируем тему письма
        subject = decode_header(msg['Subject'])[0]
        if isinstance(subject[0], bytes):
            subject = subject[0].decode(subject[1] or 'utf-8')
        else:
            subject = subject[0]
        print(f"Тема: {subject}")
        print("-" * 50)

        # Декодируем тело письма
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() in ["text/plain", "text/html"]:
                    payload = part.get_payload(decode=True)
                    if payload:
                        charset = part.get_content_charset() or 'utf-8'
                        print(payload.decode(charset))
        else:
            payload = msg.get_payload(decode=True)
            if payload:
                charset = msg.get_content_charset() or 'utf-8'
                print(payload.decode(charset))
                
        print("="*50 + "\n")