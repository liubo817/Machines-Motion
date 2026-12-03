import paramiko as pm
import socket

print("Getting IPv4 address...")
hostname = socket.gethostname()
local_ipv4 = socket.gethostbyname(hostname)
print(f"Retrieved IPv4: {local_ipv4}")

# TO-DO: Get local IPv4 ip address automaticly. 
#local_ip = "192.168.1.125"     # The IPv4 address from ipconfig. Can also be used for manually changing it so something else, i.e. testing.
local_ip = local_ipv4           # The IPv4 address from ipconfig. This is the one that has been pulled automaticly from the pc runnign it.

ssh = pm.SSHClient()
ssh.set_missing_host_key_policy(pm.AutoAddPolicy())

ip = "192.168.1.1"
user = "root"
pwd = "RunningIntoTheSky#1"

try:
    print('Attempting connection...')
    ssh.connect(ip, username=user, password=pwd, timeout=5)
    print('Connection established.')

    print('Changing directory to config and running script..')
    stdin, stdout, stderr = ssh.exec_command('cd ../etc/config && ./ChangeDNS change_dns_ip ' + local_ip)
    print(f'stdout: {stdout.read()}')

    print("IP has been changed.")
    #print("Exiting")
    #ssh.close()

except Exception as e:
    print('Connection failed.')
    print('Something whent wrong!')
    print(f'Error: \n  >> {e}')
    ssh.close()
finally:
    print('Finally exiting.')
    ssh.close()