# Instalar con pip install opencv-python
import cv2
import time
from emailing import send_email
import glob

from threading import Thread


video = cv2.VideoCapture(0)  # 0 para usar la cámara instalada
time.sleep(1)

# el frame con el que se compara si hay movimiento o no
first_frame =None
status_list = []
count = 1


def clean_folder()
    print("Inicio de limpieza")
    images = glob.glob("images/*.png")
    for image in images:
        os.remove(image)
    print("Fin de limpieza")


while True:
    status = 0 # flag para controlar cuantos email se envían
    check, frame = video.read()



    # convertimos la imagen a gris para que el frame no tenga tantos datos
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Aplicamos desenfoque gausiano que facilita los cálculos
    gray_frame_gau = cv2.GaussianBlur(gray_frame, (21, 21), 0)

    # el marco gray_frame_gauss lo fijamos
    #cv2.imshow("Mi video", gray_frame_gau)

    if first_frame is None:
        first_frame = gray_frame_gau

    # comparamos los frame
    delta_frame = cv2.absdiff(first_frame, gray_frame_gau)

    thresh_frame = cv2.threshold(delta_frame, 60, 255, cv2.THRESH_BINARY)[1]
    dil_frame = cv2.dilate(thresh_frame, None, iterations=2)
    # cv2.imshow("My video", dil_frame)

    contours, check = cv2.findContours(dil_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        #Si es un objeto fake continuamos. Si el tamaño del rectángulo es menor que 5000 -> No es un objeto
        if cv2.contourArea(contour) < 5000:
            continue
        (x, y, w, h) = cv2.boundingRect(contour)
        rectangle = cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 3)
        if rectangle.any():
            status = 1
            # Guardar imágenes
            # carpeta = "images"
            cv2.imwrite(f"images/{count}.png", frame)
            count = count + 1
            # Guardamos todas las imágenes y seleccionamos la del medio que es que más encuadre debe tener
            all_images = glob.glob("images/*.png")

            index = int(len(all_images) / 2)
            image_with_object = all_images[index]

    status_list.append(status)
    status_list = status_list[-2:]

    #el objeto sale del marco enviamos el email
    if status_list[0] == 1 and status_list[1] == 0:
        # Antes de usar hilos (threads)
        #   send_email(image_with_object, "Nuevo cliente")
        #   clean_folder()

        # Preparamos los hilos
        email_thread =Thread(target=send_email, args=(image_with_object, "Nuevo cliente", ))
        email_thread.daemon = True
        clean_thread = Thread(target=clean_folder)
        clean_thread.daemon = True
        # Arrancamos los hilos
        email_thread.start()

    print(status_list)
    cv2.imshow("Video", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

# liberar el video y la cámara se apaga
video.release()

#limpiando la carpeta cuando termina el video conseguimos que se sigan enviando correos sin miedo a que se borre la imagen
lean_thread.start()


if __name__ == "__main::":
    send_email(image_path="images/19.png", message="Hola")