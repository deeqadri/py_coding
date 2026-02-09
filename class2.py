class Network_device():
    def set_info(self, name, os,ip,user='cisco',pw='cisco'):
        self.name=name
        self.ip_address=ip
        self.os_type=os
        self.username=user
        self.password=pw
    def print_device_info(device_list):
        pass

dev1=Network_device()
dev1.set_info('rtrl','ios','1.1.1.1')

print(dev1.username,dev1.ip_address)


