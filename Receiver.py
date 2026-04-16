import socket
def decrypt(ct,key):
    result=""
    for i in range(len(ct)):
        result+=chr(ord(ct[i])^ord(key[i]))
    return result
receiver=socket.socket()
receiver.bind(("localhost",7000))
receiver.listen(1)
conn,addr=receiver.accept()
data=conn.recv(1024).decode()
ct,key=data.split("|")
plaintext=decrypt(ct,key)
print("Received ciphertext: ",[ord(c) for c in ct])
print("Receiver key: ",key)
print("Decrypted text: ",plaintext)
conn.close()
receiver.close()
