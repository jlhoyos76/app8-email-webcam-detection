import smtplib
from email.message import EmailMessage


def send_email(image_path, message):

    # image_path_ok= image_path.replace("\\", "\")
    with open(image_path, 'rb') as image_file:
        content = image_file.read()

    # 1. Configuración de credenciales y servidor
    EMAIL_ADDRESS = "jlhoyos76@gmail.com"
    EMAIL_PASSWORD = "nmsh ugbf uyrc rlwd"  # Contraseña de aplicaciones
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 465

    # 2. Crear el contenido del mensaje
    msg = EmailMessage()
    msg['Subject'] = "Nuevo cliente detectado"
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = "jlhoyosgarcia@hotmail.com"
    msg.set_content(message)
    msg.add_attachment(content, maintype="image", subtype="png", filename="image.png")

    # 3. Enviar el correo
    try:
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
        print("¡Correo enviado con éxito!")
    except Exception as e:
        print(f"Error al enviar el correo: {e}")


    