import cv2
import time

camara = cv2.VideoCapture(0, cv2.CAP_DSHOW)
print("Iniciando cámara... dale un momento para calentar")

# Espera un poco más para que el hardware reaccione
time.sleep(3) 

while True:
    ret, frame = camara.read()
    
    # Si el frame llega vacío, saltamos al siguiente ciclo sin intentar mostrarlo
    if not ret or frame is None:
        continue 

    # Aquí va tu lógica de detección o solo mostrar la imagen
    cv2.imshow('Proyecto Paul - Reconocimiento', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camara.release()
cv2.destroyAllWindows()