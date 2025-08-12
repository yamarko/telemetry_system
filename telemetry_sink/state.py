class TelemetryState:
    def __init__(self):
        self.received_bytes = 0
        self.buffer = []
        self.buffer_size_bytes = 0
