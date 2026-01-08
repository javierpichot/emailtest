import imaplib
import email
from email.header import decode_header

def conectar_y_listar():
    # 1. Solicitar credenciales al usuario
    servidor = input("Servidor IMAP (ej. imap.gmail.com): ")
    puerto = input("Puerto (ej. 993): ")
    usuario = input("Usuario (email): ")
    password = input("Contraseña: ")

    try:
        # 2. Conexión al servidor
        print(f"\nConectando a {servidor}...")
        mail = imaplib.IMAP4_SSL(servidor, int(puerto))
        
        # 3. Inicio de sesión
        mail.login(usuario, password)
        print("Conexión exitosa.\n")

        # 4. Seleccionar la bandeja de entrada (Inbox)
        mail.select("inbox")

        # 5. Buscar mensajes no leídos (UNSEEN)
        # El comando 'search' devuelve una lista de IDs de mensajes
        status, mensajes = mail.search(None, 'UNSEEN')
        
        ids_mensajes = mensajes[0].split()

        if not ids_mensajes:
            print("No tienes mensajes nuevos sin leer.")
        else:
            print(f"Tienes {len(ids_mensajes)} mensajes sin leer:\n")
            print(f"{'De':<30} | {'Asunto'}")
            print("-" * 60)

            for i in ids_mensajes:
                # Obtener el contenido del mensaje por su ID
                res, msg_data = mail.fetch(i, '(RFC822)')
                for respuesta in msg_data:
                    if isinstance(respuesta, tuple):
                        # Parsear el contenido del correo
                        msg = email.message_from_bytes(respuesta[1])
                        
                        # Decodificar el asunto
                        subject, encoding = decode_header(msg["Subject"])[0]
                        if isinstance(subject, bytes):
                            subject = subject.decode(encoding if encoding else "utf-8")
                        
                        # Obtener el remitente
                        desde = msg.get("From")
                        
                        print(f"{str(desde)[:30]:<30} | {subject}")

        # Cerrar sesión
        mail.logout()

    except Exception as e:
        print(f"Error: No se pudo conectar. Detalle: {e}")

if __name__ == "__main__":
    conectar_y_listar()