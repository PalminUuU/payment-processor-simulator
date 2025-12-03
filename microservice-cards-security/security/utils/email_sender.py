from django.conf import settings
from logging import getLogger
from smtplib import SMTP_SSL as SMTP
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from django.template.loader import render_to_string

logger = getLogger(f"utils.{__name__}")


def enviar_correo(
    *,
    sender: str,
    recipient: str,
    subject: str,
    template_file_name: str,
    context: dict = {},
) -> bool:
    """
    Envía un correo electrónico utilizando SMTP a través de smtplib.

    :param sender: Dirección de correo del remitente.
    :param recipient: Dirección de correo del destinatario.
    :param subject: Asunto del correo electrónico.
    :param body_text: Cuerpo del correo en texto plano.
    :param body_html: Cuerpo del correo en HTML.
    :param smtp_server: Dirección del servidor SMTP.
    :param smtp_port: Puerto del servidor SMTP.
    :param smtp_username: Nombre de usuario para la autenticación SMTP.
    :param smtp_password: Contraseña para la autenticación SMTP.
    :return: Verdadero si el correo se envía correctamente, Falso en caso contrario.
    """
    smtp_server = settings.SMTP_SERVER
    smtp_port = settings.SMTP_PORT
    smtp_username = settings.SMTP_USERNAME
    smtp_password = settings.SMTP_PASSWORD
    try:
        msg = MIMEMultipart("alternative")
        msg["From"] = f"HSBC UAIR <{sender}>"
        msg["To"] = recipient
        msg["Subject"] = subject

        body_html = render_to_string(template_file_name, context)
        msg.attach(MIMEText(body_html, "html"))

        conn = SMTP(host=smtp_server, port=smtp_port)
        conn.set_debuglevel(False)
        conn.login(smtp_username, smtp_password)
        try:
            conn.sendmail(sender, [recipient], msg.as_string())
            logger.info("EMAIL ENVIADO")
        except Exception as e:
            logger.exception(e)
            logger.error(f"No se pudo enviar el correo: {str(e)}")
        finally:
            conn.quit()
    except Exception as e:
        logger.error(f"No se pudo enviar el correo: {e}")
