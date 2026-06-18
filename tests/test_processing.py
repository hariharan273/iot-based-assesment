from processing.data_processing import process_sensor_data

def test_processing():
    assert process_sensor_data(25) == 50
