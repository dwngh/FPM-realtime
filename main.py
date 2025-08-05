from instance import DeviceValueInstance
from method import FrequentPatternMiningAD

method = None

def process_new_event(e):
    ins = DeviceValueInstance()
    ins.parse(e)
    # ins.send_to_hgw()
    method.process_new_event(ins)
    # mqtt_client.publish_device_value(ins)
    # print(ins.to_string())


if __name__ == '__main__':
    # mqtt_client.start()
    # firestore = FirestoreStorage()
    firestore = None
    method = FrequentPatternMiningAD('device_info_hh102.pkl', firestore)
    method.load_pretrained_rule('mahalanobis_hh102_90.model')

    # Simulate the data stream
    data_file = open("mini_hh102.txt")
    for line in data_file:
        process_new_event(line.encode('utf-8'))

