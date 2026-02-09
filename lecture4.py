# conditions
# string, numbers , bolean truth table 
# and
 #  t and f r=false
 #  t and t r=T     
 #  f and t r=false  
 #or
 #  t and f 
 #  t and t 
 #  f and t
 #Not
 #  t and f 
 #  t and t 
 #  f and t

#string eg
# >>> ipadd="1.1.1.1"
#>>> print(ipadd)
#1.1.1.1

switch ="SRX"
if 'catalyst' in switch:
    switch_type = 'catalyst'
elif 'nexus' in switch:
    switch_type = 'nexus'
elif 'SRX' in switch:
    switch_type = 'SRX'
else:
    switch_type = 'unknown'

print (switch_type)






