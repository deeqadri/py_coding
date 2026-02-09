#Dictonary 
#use keys rather then in a sequence 

#dev1=dict() -- create emply dict
#dev1={} -- creaate empty dict
# 
# 

from pprint import pprint 

devicesa={}
devicesb={"ip":"10.1.1.1","version":"15.0.1","username":"urduit","password":"pass"}

#print(devicesa)
#print(devicesb)

#pprint(devicesb)

#assigning two varaible to 1 list 

#devicesc=devicesb

#pprint(devicesc)


#shallow copy

devx=devicesb.copy()

#pprint(devx)

#modify devx
devx['version']='1.1'

pprint(devx)
pprint(devicesb)





