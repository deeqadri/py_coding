#my_list=list() -- creates empty list
#my_list=[] -- creates empty list
#List[a,b,c]

#dev_info=['10.3.21.5','username','password']

#coverting string to a list:
#dev_string='10.3.21.5,username,password'
#device_list=device_string.split(',')

#start of code


import sys
from pprint import pprint

#create empty list 

devices_detail=[]

#opening file with read mode 
myfile = open ('key.txt','r')

#reading single line and strip:

myfile_line=myfile.readline().strip()

print('Reading line')
# print(myfile_line)
## adding comma seperated string list into the list 
devices_detail = myfile_line.split(',')
# print(devices_detail)
# print(devices_detail[1])
for items in devices_detail:
    print(items)
    



 

