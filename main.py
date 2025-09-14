import tratapdf as tp
# Objetivos da v1:
# - Receber o PDF (Pode ser um PDF full texto ou só imagem) que contém a descrição do imóvel
# - Fazer uma LLM ler/ver e interpretar o PDF (Saber dizer quantidade de cômodos, área e infos. importantes)
# - A partir da interpretação, gerar automaticamente a descrição do imóvel

# Parte 1 - Entrada do PDF
# Pode ser PDF puro texto ou PDF texto como imagem ou misto.
# Tenta transformar PDF em imagem

# Parte 2 - OCR
# Do PDF transformado em imagem, jogamos num reconhecedor de caracteres
# Ele deve retornar a gente um bloco de texto que vai ser jogado para a LLM

# Parte 3 - LLM
# Recebe o bloco de texto do OCR e aprende a descrição do imóvel
# Quero a opção de: Responder perguntas sobre o imóvel ou Gerar texto de descrição do imóvel baseado num modelo.
def main():
    tp.tratamentopdf("PDFs/teste3.pdf")

main()