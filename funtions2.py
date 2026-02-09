import paramiko
import sys
import time


def connection(ip,uname,pwd,port):
    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh_client.connect(hostname=ip,
                    username=uname,
                    password=pwd,
                    port=port)
    return ssh_client.invoke_shell()
    

call=connection('devnetsandboxiosxe.cisco.com','admin','C1sco12345',22)

call.send("show ip int brief \n")
output=call.recv(1000000)
output_str=output.decode('utf-8')
print(output_str, file=open("output.txt","a"))#prints output on to the txt file not on screen
print(output)

