#ping check
import pexpect
ping = pexpect.spawn('ping -c 5 127.0.0.1')
result = ping.expect([pexpect.EOF,pexpect.TIMEOUT])
print (ping.before)

