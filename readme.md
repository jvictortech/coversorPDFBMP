📄 Conversor PDF para BMP

Sistema desenvolvido para conversão de arquivos PDF em imagens BMP, com foco em uso interno hospitalar, garantindo compatibilidade com sistemas que suportam exclusivamente o formato bitmap.

🏥 Contexto

Muitos exames e laudos são gerados por sistemas externos e não pertencentes ao ambiente institucional. Esses arquivos, geralmente em PDF, não podem ser importados diretamente no sistema principal da unidade.

Este projeto resolve esse problema de forma simples, segura e eficiente.

🔒 Segurança

Diferente de conversores online, este sistema:

✅ Funciona 100% offline
✅ Não envia dados para a internet
✅ Protege informações sensíveis de pacientes
✅ Está alinhado com a Lei Geral de Proteção de Dados
⚙️ Funcionalidades
📄 Conversão de PDF para BMP
📂 Suporte a múltiplos arquivos
🖥️ Interface gráfica amigável
🚀 Execução via .exe (sem necessidade de instalar Python)
📁 Abertura automática da pasta de saída
🏷️ Manutenção do nome original dos arquivos
🛠️ Tecnologias Utilizadas
Python
Tkinter
pdf2image
Pillow
Poppler
PyInstaller
📦 Como Usar
🔹 Versão Executável (.exe)
Baixe o arquivo ConversorBMP.exe
Execute normalmente
Clique em Selecionar PDF
Escolha um ou mais arquivos
Aguarde a conversão

📁 Os arquivos serão salvos em:
mesma pasta do PDF → /saida_bmp
🔹 Rodando via código (desenvolvedor)
pip install -r requirements.txt
python src/main.py
📁 Estrutura do Projeto
conversor/
 ├── src/
 │    ├── main.py
 │    ├── ui.py
 │    ├── converter.py
 │    ├── assets/
 │    └── poppler/
 ├── dist/
 ├── build/
 └── README.md
🚀 Gerando o Executável
pyinstaller --onefile --windowed --name ConversorBMP \
--icon=src/assets/icone.ico \
--add-data "src/assets;assets" \
--add-data "src/poppler;poppler" \
src/main.py
📊 Benefícios
✔️ Segurança no tratamento de dados
✔️ Independência de ferramentas externas
✔️ Padronização de arquivos
✔️ Backup interno de exames
🧠 Considerações

Este projeto foi desenvolvido para atender uma necessidade real da unidade, proporcionando maior controle sobre os dados e melhorando o fluxo operacional.

👨‍💻 Autor
João Victor Silva
Técnico em Informática
Tecnologia da Informação - HRPT

📌 Licença

Uso interno institucional.