import json
from datetime import datetime
import requests

def get_numerical_value(value):
    if value in ['ON', 'OPEN']:
        return 1
    if value in ['OFF', 'CLOSE']:
        return 0
    return int(value)


class DeviceValueInstance:
    def __init__(self, timestamp=None, device_id=None, value=None):
        self.timestamp = timestamp
        self.device_id = device_id
        self.value = value

    def parse(self, packet_data):
        packet_data = packet_data.decode("utf-8")
        tmp = packet_data.split('\t')
        self.timestamp = datetime.strptime(tmp[0], '%Y-%m-%d %H:%M:%S.%f')
        self.device_id = tmp[1]
        self.value = get_numerical_value(tmp[4])

    def to_string(self):
        packet = {
            'timestamp': self.timestamp.strftime("%Y-%m-%d %H:%M:%S.%f"),
            'id': self.device_id,
            'value': self.value
        }

        return json.dumps(packet)

    def send_to_hgw(self):
        url = None
        if self.device_id[0] in ['D', 'M']:
            url = f"http://192.168.1.222:51828/?accessoryId={self.device_id}&state={'true' if self.value > 0 else 'false'}"
        else:
            url = f"http://192.168.1.222:51828/?accessoryId={self.device_id}&value={self.value}"

        response = requests.get(url)
        print(response.json())

    @staticmethod
    def get_channel():
        return "/home_1/devices"

