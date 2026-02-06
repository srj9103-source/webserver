# import socket module
from socket import *
# In order to terminate the program
import sys
import os
from email.utils import formatdate


def webServer(port=13331):
  serverSocket = socket(AF_INET, SOCK_STREAM)

  #Prepare a server socket
  serverSocket.bind(("", port))

  #Fill in start
  serverSocket.listen(1)
  #Fill in end

  while True:
    #Establish the connection

    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()  #Fill in start -are you accepting connections?     #Fill in end

    try:
      message = connectionSocket.recv(4096).decode("iso-8859-1")  #Fill in start -a client is sending you a message   #Fill in end
      filename = message.split()[1]

      #opens the client requested file.
      f = open(filename[1:], "rb")     #fill in start              #fill in end   )

      #This variable can store the headers you want to send for any valid or invalid request.
      #Fill in start
      file_path = filename[1:]
      content_length = os.path.getsize(file_path)

      outputdata = b"HTTP/1.1 200 OK\r\n"
      outputdata += b"Date: " + formatdate(usegmt=True).encode("ascii") + b"\r\n"
      outputdata += b"Server: JogiPythonWebServer/1.0\r\n"
      outputdata += b"Connection: close\r\n"
      outputdata += f"Content-Length: {content_length}\r\n".encode("ascii")

      #Content-Type is an example on how to send a header as bytes. There are more!
      outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"

      #Note that a complete header must end with a blank line
      outputdata += b"\r\n"
      #Fill in end

      for i in f: #for line in file
        #Fill in start - append your html file contents
        outputdata += i
        #Fill in end

      f.close()

      #Send the content of the requested file to the client (don't forget the headers you created)!
      #Send everything as one send command, do not send one line/item at a time!

      # Fill in start
      connectionSocket.send(outputdata)
      # Fill in end

      connectionSocket.close() #closing the connection socket

    except Exception as e:
      # Send response message for invalid request due to the file not being found (404)
      # Remember the format you used in the try: block!
      #Fill in start
      body = b"<!doctype html><html><head><title>404 Not Found</title></head><body><h1>404 Not Found</h1></body></html>"
      outputdata = b"HTTP/1.1 404 Not Found\r\n"
      outputdata += b"Date: " + formatdate(usegmt=True).encode("ascii") + b"\r\n"
      outputdata += b"Server: JogiPythonWebServer/1.0\r\n"
      outputdata += b"Connection: close\r\n"
      outputdata += f"Content-Length: {len(body)}\r\n".encode("ascii")
      outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"
      outputdata += b"\r\n"
      outputdata += body
      connectionSocket.send(outputdata)
      #Fill in end

      #Close client socket
      #Fill in start
      connectionSocket.close()
      #Fill in end


if __name__ == "__main__":
  webServer(13331)