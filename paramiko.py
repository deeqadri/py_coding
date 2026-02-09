import paramiko
import sys
import time
import re

ip_address='devnetsandboxiosxe.cisco.com'
username='admin'
password='C1sco12345'
port=22

print ('----Attempting paramiko connection to :',ip_address)

#Create paramiko session 
ssh_client = paramiko.SSHClient()

#missing host key policy since we dont have the SSH key

#saved in the 'known_host' file 

ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

#Make the connection to our host 

ssh_client.connect(hostname=ip_address,
                    username=username,
                    password=password,
                    port=22)

# if there is an issue paramiko will throw an exception
# so the ssh request must have been succeeded

print('------Sucess! Connected to:',ip_address)
print('------Sucess! Connected to:',username)
print('------Sucess! Connected to:',port)

#issung command and reading output
#stdin to pass the command
#stdout to collect output
#stderr to report error 

##stdin, stdout, stderr = ssh_client.exec_command('show version')

conn=ssh_client.invoke_shell() #starting a session
conn.send("\n") ##enter command
conn.send("show ip int brief \n")
conn.send(" ")

time.sleep(5)
output=conn.recv(10000)#max amount of data to be recieved 
#print(output)

output_str=output.decode('utf-8')#in layman term makes the data recived readble 
print(output_str, file=open("output.txt","a"))#prints output on to the txt file not on screen

#now its time to read the file.

Found=False #if we dont find a match it will lead to not found.

myfile=open("output.txt",'r')
#erstion_pattern=re.compile('(Version 17.[0-9].[0-9]*)
#pattern = re.compile(r"Version 17\.12\.02", re.IGNORECASE)
verstion_pattern=re.compile(r"Version 17\.12\.02", re.IGNORECASE)
##print(verstion_pattern)
for line in myfile.readline():
    test=re.findall(verstion_pattern,str(line))
    if test:
        print(test)
        Found=True

if not Found:
    print("match not found")
        
