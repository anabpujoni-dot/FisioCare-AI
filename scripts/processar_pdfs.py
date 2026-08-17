from pathlib import Path
from pypdf import PdfReader

# Define as pastas do projeto
pasta_pdfs = Path("base_conhecimento/pdfs")
pasta_saida = Path("base_conhecimento/textos_processados")

# Garante que a pasta de saída exista
pasta_saida.mkdir(parents=True, exist_ok=True)

# Procura todos os arquivos PDF
arquivos_pdf = list(pasta_pdfs.glob("*.pdf"))

print(f"{len(arquivos_pdf)} PDFs encontrados.\n")

for arquivo in arquivos_pdf:
    print(f"Processando: {arquivo.name}")

    leitor = PdfReader(arquivo)
    texto_completo = ""

    for pagina in leitor.pages:
        texto = pagina.extract_text()

        if texto:
            texto_completo += texto + "\n"

    # Cria o nome do arquivo de saída
    arquivo_saida = pasta_saida / f"{arquivo.stem}.txt"

    # Salva o texto extraído
    arquivo_saida.write_text(
        texto_completo,
        encoding="utf-8"
    )

    print(f"  Páginas: {len(leitor.pages)}")
    print(f"  Caracteres extraídos: {len(texto_completo)}")
    print(f"  Arquivo salvo em: {arquivo_saida}\n")