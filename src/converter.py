import os
from pdf2image import convert_from_path


def converter_pdf(caminho_pdf, poppler_path):
    imagens = convert_from_path(
    caminho_pdf,
    poppler_path=poppler_path,
    fmt="bmp"
)

    # Nome do arquivo sem extensão
    nome_base = os.path.splitext(os.path.basename(caminho_pdf))[0]

    # Pasta de saída padrão
    pasta_saida = os.path.join(
        os.path.dirname(caminho_pdf),
        "saida_bmp"
    )

    os.makedirs(pasta_saida, exist_ok=True)

    for i, img in enumerate(imagens):
        caminho_imagem = os.path.join(
            pasta_saida,
            f"{nome_base}_pagina_{i+1}.bmp"
        )
        img.save(caminho_imagem, "BMP")

    return pasta_saida

