####READ FILE 


print ("hello")
file = open('key.txt','r')

# reading device information line by line 

Name = file.readline().strip()
name2 =file.readline() .strip()
name3=file.readline().strip()
print ('Hostname', Name)
print ('second_line',name2)
print ('second_line',name3)




### write on a file 
# import sys

# mystring = "written by danish"

# myfile = open ('key.txt','w')
# myfile.write (mystring)
# myfile.close()

# ## reading it back

# myfile = open('key.txt','r')
# file=myfile.read(10)
# print(file)
# myfile.close()