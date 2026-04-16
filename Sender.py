import socket
def encrypt(text,key):
    result=""
    for i in range(len(text)):
        result+=chr(ord(text[i])^ord(key[i]))
    return result
sender=socket.socket()
sender.connect(("localhost",7000))
text=input("Enter the text to be sent: ")
key=input("Enter the key: ")
ct=encrypt(text,key)
data=ct+"|"+key
sender.send(data.encode())
print("Data sent to receiver: ",[ord(c) for c in ct])
sender.close()

