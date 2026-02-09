app_ver='Version 4.0.5'

print('vulnerable devices')
print('-----------------')

#reading file 
myfile=open ('devices.txt','r')
for lines in myfile:
    devicelist=lines.strip().split(',')
    #getting info from devices.txt
    #putting information in directory 
    device_info={} #create directory
    device_info['name']=devicelist[0]
    device_info['ip']=devicelist[2]
    device_info['version']=devicelist[3]
    
    #comparing version
    if device_info['version']!=app_ver:
        print('devices',device_info['name'],'Version',device_info['version'])

