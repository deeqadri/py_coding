### write on a file 
import sys

mystring = "written by danish"
myfile = open ('new1.txt','w')
myfile.write (mystring)
myfile.close()

## reading it back

myfile = open('new1.txt','r')
# file=myfile.read(10)
file=myfile.readline().strip()
print(file)
myfile.close()