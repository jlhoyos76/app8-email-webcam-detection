import cv2
import time
from emailing import send_email

video = cv2.VideoCapture(0)  # 0 para usar la cámara instalada
time.sleep(1)

# el frame con el que se compara si hay movimiento o no
first_frame =None
status_list = []
while True:
    status = 0 # flag para controlar cuantos email se envían

    check, frame = video.read()
    # convertimos la imagen a gris para que el frame no tenga tantos datos
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Aplicamos desenfeque gausiano que facilita los cálculos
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

    status_list.append(status)
    status_list = status_list[-2:]

    #el objeto sale del marco enviamos el email
    if status_list[0] == 1 and status_list[1] == 0:
        send_email()

    print(status_list)
    cv2.imshow("Video", frame)

    key = cv2.waitKey(1)

    if key == ord('q'):
        break

# liberar el video y la cámara se apaga
video.release()
