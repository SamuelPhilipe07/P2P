# Arquivo: src/rendezvous.py
import socket
import json

class RendezvousClient:
    def __init__(self, server_ip, server_port, my_ip, my_port, name, namespace):
        self.server_address = (server_ip, server_port)
        self.my_data = {
            "namespace": namespace,
            "name": name,
            "port": my_port,
            "ttl": 7200
        }

    def _send_request(self, request_dict):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(5.0) 
                s.connect(self.server_address)

                msg_str = json.dumps(request_dict) + "\n"
                s.sendall(msg_str.encode('utf-8'))

                response_data = s.recv(4096)
                
                if not response_data:
                    return {"status": "ERROR", "message": "Empty response"}

                response_str = response_data.decode('utf-8').strip()
                return json.loads(response_str)

        except json.JSONDecodeError:
            return {"status": "ERROR", "message": "Invalid JSON response"}
        except socket.timeout:
            return {"status": "ERROR", "message": "Connection timed out"}
        except Exception as e:
            return {"status": "ERROR", "message": str(e)}

    def register(self):
        req = {
            "type": "REGISTER",
            "namespace": self.my_data["namespace"],
            "name": self.my_data["name"],
            "port": self.my_data["port"],
            "ttl": self.my_data["ttl"]
        }
        return self._send_request(req)

    def discover(self, target_namespace=None):
        req = {"type": "DISCOVER"}
        if target_namespace:
            req["namespace"] = target_namespace
        
        return self._send_request(req)

    def unregister(self):
        req = {
            "type": "UNREGISTER",
            "namespace": self.my_data["namespace"],
            "name": self.my_data["name"],
            "port": self.my_data["port"]
        }
        return self._send_request(req)