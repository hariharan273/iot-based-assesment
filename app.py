from communication.device_comm import connect_device
from processing.data_processing import process_sensor_data
from integration.system_integration import integrate_system

print(connect_device())
print(process_sensor_data(25))
print(integrate_system())
