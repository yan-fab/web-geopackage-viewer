# Web GeoPackage Viewer 🗺️

Um visualizador e gerenciador web de arquivos **GeoPackage (.gpkg)** que roda 100% no lado do cliente (navegador), desenvolvido para analisar e sobrepor mapas espaciais sem a necessidade de instalar hard-softwares GIS como o QGIS, ou subir servidores pesados de banco de dados (como PostGIS).

![Print do Visualizador](https://raw.githubusercontent.com/yan-fab/web-geopackage-viewer/master/docs/demo.png) *(Imagem de exemplo)*

## 🚀 Funcionalidades

- **Leitura Nativa no Navegador (Serverless Frontend):** Utiliza a tecnologia WebAssembly (WASM) para ler o banco de dados interno de arquivos pesados locais sem precisar enviar os dados para a nuvem.
- **Gerenciador de Camadas Personalizado:** Interface lateral para empilhamento visual. Você pode escolher qual mapa renderiza por cima do outro usando um sistema de ordenação em tempo real (Painéis Z-Index do Leaflet).
- **Tabela de Atributos:** Inspecione os dados tabulares "crus" injetados dentro de cada vetor com um único clique no botão (📊). As tabelas se auto-formatam com as colunas reais do arquivo, limitadas a 1000 registros simultâneos para evitar o travamento do DOM.
- **Suporte a Geometria OGC:** Implementado utilizando a variante de espionagem geoespacial do pacote `sql.js` (mantida pela Inteligência NGA Americana) o que previne erros de ausência de funções matemáticas (`_RegisterExtensionFunctions.apply is not a function`).

## 🛠️ Stack Tecnológica

- HTML5, CSS3 e Vanilla Javascript puros.
- **[Leaflet](https://leafletjs.com/):** Motor de renderização de mapas 2D e controle de câmera/zoom com mapa-base padrão do OpenStreetMap.
- **[sql.js (Versão Customizada)](https://github.com/ngageoint/geopackage-js):** Motor do banco de dados SQLite injetado via WebAssembly.
- **[@ngageoint/geopackage](https://github.com/ngageoint/geopackage-js):** Interpretador em Javascript para arquivos no padrão OGC GeoPackage.
- **[leaflet-geopackage](https://github.com/ngageoint/leaflet-geopackage):** Conector para traduzir entidades do GeoPackage para camadas SVG/Canvas no Leaflet.

## 💻 Como rodar na sua máquina

Para que o WebAssembly (`.wasm`) seja carregado adequadamente pelo navegador, o arquivo HTML *não* pode ser aberto pelo duplo clique (`file://`), devido às políticas rígidas de CORS (Cross-Origin Resource Sharing).
Você precisa rodar a página usando um servidor HTTP estático local. 

Se você já tiver o Python instalado, basta executar na mesma pasta do arquivo:

```bash
# Inicia um servidor HTTP na porta 8081
python run_server.py
```
> O arquivo `run_server.py` é apenas um atalho simplificado para o módulo nativo `python -m http.server 8081`.

Após iniciar, abra o seu navegador no endereço: [http://localhost:8081](http://localhost:8081).

## 📄 Licença

Este projeto é licenciado sob a licença [MIT](LICENSE). Você é livre para usá-lo, modificá-lo e distribuí-lo.
