📄 Conversor PDF para BMP<br>

Sistema desenvolvido para conversão de arquivos PDF em imagens BMP, com foco em uso interno hospitalar, garantindo compatibilidade com sistemas que suportam exclusivamente o formato bitmap.

🏥 Contexto<br>

Muitos exames e laudos são gerados por sistemas externos e não pertencentes ao ambiente institucional. Esses arquivos, geralmente em PDF, não podem ser importados diretamente no sistema principal da unidade.

Este projeto resolve esse problema de forma simples, segura e eficiente.

🔒 Segurança<br>

<br>Diferente de conversores online, este sistema:<br>

✅ Funciona 100% offline<br>
✅ Não envia dados para a internet<br>
✅ Protege informações sensíveis de pacientes<br>
✅ Está alinhado com a Lei Geral de Proteção de Dados<br>
⚙️ Funcionalidades<br>
📄 Conversão de PDF para BMP<br>
📂 Suporte a múltiplos arquivos<br>
🖥️ Interface gráfica amigável<br>
🚀 Execução via .exe (sem necessidade de instalar Python)<br>
📁 Abertura automática da pasta de saída<br>
🏷️ Manutenção do nome original dos arquivos<br>
🛠️ Tecnologias Utilizadas<br>
Python<br>
Tkinter<br>
pdf2image<br>
Pillow<br>
Poppler<br>
PyInstaller<br>
📦 Como Usar<br>
🔹 Versão Executável (.exe)<br>
Baixe o arquivo ConversorBMP.exe<br>
Execute normalmente<br>
Clique em Selecionar PDF<br>
Escolha um ou mais arquivos<br>
Aguarde a conversão<br>

📁 Os arquivos serão salvos em:<br>
mesma pasta do PDF → /saida_bmp<br>
🔹 Rodando via código (desenvolvedor)<br>
pip install -r requirements.txt<br>
python src/main.py<br>
📁 Estrutura do Projeto<br>
conversor/<br>
 ├── src/<br>
 │    ├── main.py<br>
 │    ├── ui.py<br>
 │    ├── converter.py<br>
 │    ├── assets/<br>
 │    └── poppler/<br>
 ├── dist/<br>
 ├── build/<br>
 └── README.md<br>
🚀 Gerando o Executável<br>
pyinstaller --onefile --windowed --name ConversorBMP \<br>
--icon=src/assets/icone.ico \<br>
--add-data "src/assets;assets" \<br>
--add-data "src/poppler;poppler" \<br>
src/main.py<br>
📊 Benefícios<br>
✔️ Segurança no tratamento de dados<br>
✔️ Independência de ferramentas externas<br>
✔️ Padronização de arquivos<br>
✔️ Backup interno de exames<br>
🧠 Considerações<br>

Este projeto foi desenvolvido para atender uma necessidade real da unidade, proporcionando maior controle sobre os dados e melhorando o fluxo operacional.

👨‍💻 Autor<br>
João Victor Silva<br>
Técnico em Informática<br>
Tecnologia da Informação - HRPT<br>

📌 Licença<br>

Uso interno institucional.<br>
