# exercise_9_server_class.py
# Description: Demonstrates Object-Oriented Programming (OOP) by defining a Server class.

class Server:
    # __init__ is the constructor. It runs automatically when you create a new Server.
    def __init__(self, ip_address, status="Offline"):
        self.ip_address = ip_address
        self.status = status
        # 'self' refers to the specific object being created. 
        # Every server will have its own unique IP and status.

    # A method is a function that belongs to a class.
    def start(self):
        self.status = "Online"
        print(f"[{self.ip_address}] Server is starting... Status: {self.status}")

    def stop(self):
        self.status = "Offline"
        print(f"[{self.ip_address}] Server is stopping... Status: {self.status}")

if __name__ == "__main__":
    # 1. Instantiate (create) three server objects
    server1 = Server("192.168.1.10")
    server2 = Server("192.168.1.11")
    server3 = Server("10.0.0.50")

    # Put them in a list so we can iterate over them
    server_fleet = [server1, server2, server3]

    print("--- Booting up the Fleet ---")
    
    # 2. Loop through the servers and start them
    for server in server_fleet:
        server.start()

    print("\n--- Taking the Fleet Offline ---")
    
    # 3. Loop through the servers and stop them
    for server in server_fleet:
        server.stop()
