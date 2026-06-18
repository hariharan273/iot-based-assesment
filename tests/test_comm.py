from communication.device_comm import connect_device

def test_device():
    assert connect_device() == 'Device Connected'
