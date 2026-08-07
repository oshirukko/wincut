from picamera2 import Picamera2
from datetime import datetime

def capture(height, width, cnt):
    picam2 = Picamera2()

    config = picam2.create_still_configuration(main={"size": (width, height)})
    picam2.configure(config)

    picam2.start()

    now = datetime.now()
    ms = int(now.microsecond / 1000) 
    filename = now.strftime(f"cnt_{cnt}_%Y%m%d-%H%M%S") + f"{ms:03d}.jpg"

    picam2.capture_file(filename)

    picam2.close()

    print("Saved:", filename)


if __name__ == "__main__":
    capture(720, 1280, 0)
