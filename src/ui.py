import threading
import os
import sys
from tkinter import Tk, Button, Label, filedialog, Frame
from PIL import Image, ImageTk
from converter import converter_pdf


# ================= BASE PATH =================
def get_base_path():
    if hasattr(sys, '_MEIPASS'):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))

BASE_DIR = get_base_path()

import tempfile
import shutil

def get_poppler_path():
    base_path = get_base_path()

    # caminho dentro do exe
    origem = os.path.join(base_path, "poppler")

    # pasta temporária
    destino = os.path.join(tempfile.gettempdir(), "poppler_runtime")

    # copia se ainda não existir
    if not os.path.exists(destino):
        shutil.copytree(origem, destino)

    return os.path.join(destino, "Library", "bin")


POPPLER_PATH = get_poppler_path()


# ================= FUNÇÕES =================
def redimensionar_imagem(img, largura_max, altura_max):
    largura, altura = img.size
    proporcao = min(largura_max / largura, altura_max / altura)

    nova_largura = int(largura * proporcao)
    nova_altura = int(altura * proporcao)

    return img.resize((nova_largura, nova_altura))


def executar_conversao_multiplos(lista_arquivos):
    try:
        total = len(lista_arquivos)

        for i, caminho in enumerate(lista_arquivos, start=1):
            status_label.config(
                text=f"⏳ Convertendo {i}/{total}:\n{os.path.basename(caminho)}"
            )
            janela.update()

            pasta = converter_pdf(caminho, POPPLER_PATH)

        status_label.config(text="✅ Todos os arquivos foram convertidos!")
        os.startfile(pasta)

    except Exception as e:
        status_label.config(text=f"❌ Erro: {e}")


def selecionar_pdf():
    arquivos = filedialog.askopenfilenames(
        title="Selecione um ou mais PDFs",
        filetypes=[("PDF", "*.pdf")]
    )

    if arquivos:
        thread = threading.Thread(
            target=executar_conversao_multiplos,
            args=(arquivos,)
        )
        thread.start()


# ================= INTERFACE =================
def iniciar_interface():
    global janela, status_label

    janela = Tk()
    janela.title("Conversor PDF para BMP")

    # Ícone
    try:
        icone_path = os.path.join(BASE_DIR, "assets", "icone.ico")
        janela.iconbitmap(icone_path)
    except:
        pass

    janela.geometry("420x450")
    janela.resizable(False, False)

    # ===== HEADER =====
    header = Frame(janela)
    header.pack(pady=15)

    try:
        img_topo = Image.open(os.path.join(BASE_DIR, "assets", "logohrpt.png"))
        img_topo = redimensionar_imagem(img_topo, 300, 120)
        logo_topo = ImageTk.PhotoImage(img_topo)

        lbl_topo = Label(header, image=logo_topo)
        lbl_topo.image = logo_topo  # evita sumir
        lbl_topo.pack()
    except:
        Label(header, text="[Logo Topo]").pack()

    # ===== CONTEÚDO =====
    frame = Frame(janela)
    frame.pack(expand=True)

    Label(
        frame,
        text="Conversor PDF para BMP",
        font=("Segoe UI", 16, "bold")
    ).pack(pady=(5, 2))

    Label(
        frame,
        text="Selecione arquivos PDF para converter em imagens BMP",
        font=("Segoe UI", 9),
        fg="gray"
    ).pack(pady=(0, 10))

    Button(
        frame,
        text="Selecionar PDF",
        width=22,
        height=2,
        command=selecionar_pdf
    ).pack(pady=15)

    status_label = Label(
        frame,
        text="",
        wraplength=350
    )
    status_label.pack(pady=10)

    # ===== FOOTER =====
    footer = Frame(janela)
    footer.pack(side="bottom", pady=20)

    Label(
        footer,
        text="Desenvolvido por Tecnologia da Informação - HRPT",
        font=("Segoe UI", 8, "italic"),
        fg="#555"
    ).pack(pady=(0, 5))

    try:
        img_footer = Image.open(os.path.join(BASE_DIR, "assets", "rodapehrpt.png"))
        img_footer = redimensionar_imagem(img_footer, 280, 100)
        logo_footer = ImageTk.PhotoImage(img_footer)

        lbl_footer = Label(footer, image=logo_footer)
        lbl_footer.image = logo_footer  # evita sumir
        lbl_footer.pack()
    except:
        Label(footer, text="[Logo Footer]").pack()

    janela.mainloop()