#netmiko based on paramiko - purpose is to establish ssh connection 
import netmiko
ip_address='devnetsandboxiosxec8k.cisco.com'
username='danishqadri79'
password='0zW_K4-lYjRl1O'
port=22

connection=netmiko.ConnectHandler(ip=ip_address, device_type="cisco_ios", username=username, password=password, port=port)

# print(connection.send_command("show ip int brief"))
print(connection.send_command("show version"))
# print(connection.send_command("show ip route"))

connection.disconnect()








