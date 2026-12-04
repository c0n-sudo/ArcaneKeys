from protocol import build_wpm_message
import serial


PORT = "COM3"
SERIAL_SPEED = 115200

def open_connection():
    return serial.Serial(PORT, SERIAL_SPEED)

class FakeConnection:
    def __init__(self):
        self.received = []

    def write(self, data):
        self.received.append(data)
        return len(data)

def send_wpm(connection, wpm):
    return connection.write(build_wpm_message(wpm))


if __name__ == "__main__":
    fake = FakeConnection()
    send_wpm(fake, 73)
    assert fake.received == [build_wpm_message(73)]
    print("Test ok")