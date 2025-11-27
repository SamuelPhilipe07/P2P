# Arquivo: main.py
import time
import sys
from src.rendezvous import RendezvousClient
from src.peer import PeerServer
from src.utils import load_config

def main():
    # 1. Carregar Configurações
    config = load_config()
    
    rdv_conf = config['rendezvous']
    peer_conf = config['peer']
    conn_conf = config['connection']
    
    print(f"[*] Inicializando peer: {peer_conf['name']}@{peer_conf['namespace']}")

    # 2. Iniciar o Servidor TCP (Ouvido)
    server = PeerServer(
        peer_conf['listen_ip'], 
        peer_conf['listen_port'],
        conn_conf['buffer_size']
    )
    server.start()

    time.sleep(1) # Espera técnica

    # 3. Configurar e Registrar no Rendezvous
    rdv_client = RendezvousClient(
        rdv_conf['address'],
        rdv_conf['port'],
        peer_conf['listen_ip'],
        peer_conf['listen_port'],
        peer_conf['name'],
        peer_conf['namespace']
    )

    try:
        resp = rdv_client.register()
        if resp['status'] == 'OK':
            print(f"[*] Registrado com sucesso! IP Público: {resp['ip']}")
        else:
            print(f"[!] Falha no registro: {resp['message']}")
            sys.exit(1)
    except Exception as e:
        print(f"[!] Erro ao conectar no Rendezvous: {e}")
        
    # 4. Loop Principal
    print("=== P2P Chat rodando (Ctrl+C para sair) ===")
    try:
        while True:
            time.sleep(10)
            try:
                print("[*] Heartbeat: Buscando peers...")
                peers = rdv_client.discover(peer_conf['namespace'])
                count = len(peers.get('peers', []))
                print(f"    {count} peers encontrados.")
            except:
                print("    (Erro ao contactar Rendezvous)")

    except KeyboardInterrupt:
        print("\n[*] Encerrando...")
    finally:
        rdv_client.unregister()
        server.stop()
        print("[*] Tchau!")

if __name__ == "__main__":
    main()