import socket

HOST = "127.0.0.1" #localhost
PORT = 6532 #Non privileged port


"""
Opening using with as statement (context manager) removes the need to manually close the socket

AF_INET uses the IPv4 address family e.g. 192.168.1.1
so we can bind using our host and port

SOCK_STREAN uses the protocol TCP(Transmission Control Protocol)

The server socket needs to: bind, listen, accept, receive(recv), send
"""
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # bind accepts a tuple
    s.bind((HOST, PORT))
    # Listen to incoming connections
    s.listen()
    # Accept connection
    cl_conn, cl_address = s.accept()
    with cl_conn:
        print (f"Connected by {cl_address}")
        while True:
            # Recieve the request data
            data = cl_conn.recv(1024) # this returns in bytes and 1024 represents the maximum bytes
            # If nothing was received break away from loop
            if not data:
                break

            print("\nRaw Data received")
            print(data)

            decoded_data = data.decode("utf-8")

            print("\nDecoded Data received")
            print(decoded_data)

            response_html = "<html><body><h1>Hello World</h1></body></html>"

            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html\r\n"
                f"Content-Length: {len(response_html)}\r\n"
                "\r\n"
                f"{response_html}"
            )

            # sendall returns the data received
            cl_conn.sendall(response.encode("utf-8"))