# Arquivo: src/peer.py
import socket
import threading

class PeerServer:
    def __init__(self, host, port, buffer_size=4096):
        self.host = host 
        self.port = port
        self.buffer_size = buffer_size
        self.running = False
        self.sock = None

    def start(self):
        self.running = True
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        try:
            self.sock.bind((self.host, self.port))
            self.sock.listen(5)
            print(f"[*] PeerServer ouvindo em {self.host}:{self.port}...")
            
            t = threading.Thread(target=self._accept_loop, daemon=True)
            t.start()
        except Exception as e:
            print(f"[!] Erro ao iniciar servidor: {e}")

    def _accept_loop(self):
        while self.running:
            try:
                client_sock, address = self.sock.accept()
                print(f"[+] Nova conexão recebida de {address}")
                
                client_thread = threading.Thread(
                    target=self._handle_client,
                    args=(client_sock, address),
                    daemon=True
                )
                client_thread.start()
            except OSError:
                break
            except Exception as e:
                print(f"[!] Erro no accept: {e}")

    def _handle_client(self, client_sock, address):
        try:
            data = client_sock.recv(self.buffer_size)
            if data:
                print(f"[{address}] Diz: {data.decode('utf-8')}")
        except Exception as e:
            print(f"[!] Erro com cliente {address}: {e}")
        finally:
            client_sock.close()

    def stop(self):
        self.running = False
        if self.sock:
            self.sock.close()