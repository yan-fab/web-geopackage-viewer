import http.server
import socketserver
import os
import sys

# Definindo a porta requisitada (8081)
PORT = 8081
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Garante que o servidor sirva arquivos a partir da pasta web_viewer
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Header essencial para evitar bloqueios de CORS (Cross-Origin Resource Sharing)
        # Permite que o JavaScript no navegador baixe os arquivos .gpkg localmente.
        self.send_header('Access-Control-Allow-Origin', '*')
        # Otimiza o cache para desenvolvimento
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

# Tratamento para evitar que a porta fique travada (Address already in use)
socketserver.TCPServer.allow_reuse_address = True

try:
    with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
        print("=====================================================")
        print(f"SERVIDOR WEB GIS INICIADO COM SUCESSO!")
        print(f"Acesse no seu navegador: http://localhost:{PORT}")
        print("=====================================================")
        print("Para desligar o servidor, pressione CTRL+C")
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServidor desligado.")
    sys.exit(0)
except OSError as e:
    if e.errno == 10048:  # Código de erro do Windows para porta em uso
        print(f"\n[ERRO] A porta {PORT} já está em uso por outro programa.")
        print("Tente alterar a variável PORT no arquivo run_server.py para 8082 ou superior.")
    else:
        print(f"\n[ERRO] Ocorreu um problema ao iniciar o servidor: {e}")
