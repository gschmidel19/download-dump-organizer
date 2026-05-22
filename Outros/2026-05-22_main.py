import os
import shutil
from datetime import datetime
import fitz  # PyMuPDF
from google import genai

# ============================================
# CONFIGURAÇÃO DA API
# ============================================

API_KEY = "AIzaSyADaUKp920z3bKWCI4RQ8-iT5JEMFWHxUM"

client = genai.Client(api_key=API_KEY)

# ============================================
# PASTA ONDE ESTÃO OS ARQUIVOS
# ============================================

PASTA_ORIGEM = r"C:\Users\noteg\OneDrive\Área de Trabalho\projeto-organizador"

# ============================================
# CRIAR PASTAS SE NÃO EXISTIREM
# ============================================

pastas = [
    "PDFs",
    "Imagens",
    "Planilhas",
    "Documentos",
    "Curriculos",
    "Contratos",
    "Procuracoes",
    "Outros"
]

for pasta in pastas:
    os.makedirs(os.path.join(PASTA_ORIGEM, pasta), exist_ok=True)

# ============================================
# EXTENSÕES
# ============================================

extensoes_imagem = [".png", ".jpg", ".jpeg"]
extensoes_planilha = [".xlsx", ".csv"]
extensoes_documento = [".docx", ".txt"]
extensoes_pdf = [".pdf"]

# ============================================
# FUNÇÃO PARA LER PDF
# ============================================

def ler_pdf(caminho_pdf):
    texto = ""

    try:
        pdf = fitz.open(caminho_pdf)

        for pagina in pdf:
            texto += pagina.get_text()

        pdf.close()

    except Exception as erro:
        print(f"Erro ao ler PDF: {erro}")

    return texto

# ============================================
# CLASSIFICAÇÃO LOCAL (SEM IA)
# ============================================

def classificar_localmente(texto):

    texto = texto.upper()

    if "PROCURAÇÃO" in texto or "PROCURACAO" in texto:
        return "Procuracoes"

    elif "CONTRATO" in texto:
        return "Contratos"

    elif "CURRÍCULO" in texto or "CURRICULO" in texto:
        return "Curriculos"

    return "PDFs"

# ============================================
# CLASSIFICAÇÃO COM IA (OPCIONAL)
# ============================================

def classificar_com_ia(texto):

    try:

        # Limita tokens
        texto = texto[:3000]

        prompt = f"""
        Classifique este documento em apenas UMA categoria:

        - Contratos
        - Procuracoes
        - Curriculos
        - PDFs

        Documento:
        {texto}
        """

        resposta = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        categoria = resposta.text.strip()

        categorias_validas = [
            "Contratos",
            "Procuracoes",
            "Curriculos",
            "PDFs"
        ]

        if categoria in categorias_validas:
            return categoria

        return "PDFs"

    except Exception as erro:
        print(f"\nErro IA: {erro}\n")

        return classificar_localmente(texto)

# ============================================
# ORGANIZAR ARQUIVOS
# ============================================

for arquivo in os.listdir(PASTA_ORIGEM):

    caminho_arquivo = os.path.join(PASTA_ORIGEM, arquivo)

    # Ignora pastas
    if os.path.isdir(caminho_arquivo):
        continue

    nome, extensao = os.path.splitext(arquivo)

    extensao = extensao.lower()

    destino = "Outros"

    # ========================================
    # IMAGENS
    # ========================================

    if extensao in extensoes_imagem:
        destino = "Imagens"

    # ========================================
    # PLANILHAS
    # ========================================

    elif extensao in extensoes_planilha:
        destino = "Planilhas"

    # ========================================
    # DOCUMENTOS
    # ========================================

    elif extensao in extensoes_documento:
        destino = "Documentos"

    # ========================================
    # PDFs
    # ========================================

    elif extensao in extensoes_pdf:

        texto_pdf = ler_pdf(caminho_arquivo)

        print("\nCONTEÚDO DO PDF:")
        print(texto_pdf[:1500])
        print("-" * 50)

        # Primeiro tenta localmente
        destino = classificar_localmente(texto_pdf)

        # Se quiser usar IA SOMENTE quando necessário:
        # destino = classificar_com_ia(texto_pdf)

    # ========================================
    # NOVO NOME COM DATA
    # ========================================

    data_hoje = datetime.now().strftime("%Y-%m-%d")

    novo_nome = f"{data_hoje}_{arquivo}"

    pasta_destino = os.path.join(PASTA_ORIGEM, destino)

    novo_caminho = os.path.join(pasta_destino, novo_nome)

    # ========================================
    # MOVER ARQUIVO
    # ========================================

    try:
        shutil.move(caminho_arquivo, novo_caminho)
        print(f"{arquivo} movido para {destino}\\{novo_nome}")

    except Exception as erro:
        print(f"Erro ao mover {arquivo}: {erro}")

print("\nOrganização concluída!")