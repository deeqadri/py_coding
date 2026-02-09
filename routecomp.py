from pprint import pprint
import re

#Create regular expression to match gigabit interface names 
#gig_pattern=re.compile('(GigabitEthernet1) ([0-9]\\/[0-9]\\/[0-9]\\/[0-9])')

gig_pattern=re.compile(r"GigabitEthernet1")



routes = {}
#Read all lines of IP route information
file=open('iproutes.txt','r')



for line in file:
    match=gig_pattern.search(line)# match for gigabit ethernet
    #check to see if we matched gigabit ethernet string
    
    if match:
        intf=match
        routes[intf]=routes[intf]+1 if intf in routes else 1
    else:
        continue
print('')
print('Number of routes per interface')
print('-----------------')
pprint(routes)
print('')




