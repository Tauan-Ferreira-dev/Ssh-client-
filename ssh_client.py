import paramiko
import sys


if len(sys.argv) < 4:
	print("Usage: python3 ssh_client.py <host> <user> <password>")
	sys.exit(1)
else:
	
	host = sys.argv[1]
	user = sys.argv[2]
	passwd = sys.argv[3]

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(host, username=user, password=passwd)

while True: 

	stdin, stdout, stderr = client.exec_command(input("Command: "))

	for line in stdout.readlines():
		print(line.strip())

	erros = stderr.readlines()
	if erros:
		print(erros)
