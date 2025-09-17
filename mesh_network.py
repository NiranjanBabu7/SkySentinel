import zmq
import json
import threading

class MeshNetwork:
    def __init__(self, port=5555):
        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.PUB)
        self.socket.bind(f"tcp://*:{port}")

    def broadcast(self, data):
        self.socket.send_string(json.dumps(data))

    def start_listener(self, port=5556):
        def listen():
            sub = self.context.socket(zmq.SUB)
            sub.connect(f"tcp://localhost:{port}")
            sub.setsockopt_string(zmq.SUBSCRIBE, "")
            while True:
                message = sub.recv_string()
                print("Received:", message)
        thread = threading.Thread(target=listen)
        thread.start()
