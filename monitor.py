import os
import shutil
import time
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# PASTA QUE VAI SER MONITORADA
from pathlib import Path

# PASTA QUE VAI SER MONITORADA
PASTA_MONITORADA = Path.home() / "Downloads"

# Categorias
TIPOS_ARQUIVO = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif"],
    "PDFs": [".pdf"],
    "Planilhas": [".xlsx", ".csv"],
    "Documentos": [".docx", ".txt"],
    "Compactados": [".zip", ".rar"],
    "Programas": [".exe", ".msi"],
    "Vídeos": [".mp4", ".mkv"],
    "Áudios": [".mp3", ".wav"]
}


def criar_pasta(nome_pasta):
    caminho = os.path.join(PASTA_MONITORADA, nome_pasta)

    if not os.path.exists(caminho):
        os.makedirs(caminho)

    return caminho


def mover_arquivo(caminho_arquivo):
    nome_arquivo = os.path.basename(caminho_arquivo)

    # Ignora pastas
    if os.path.isdir(caminho_arquivo):
        return

    extensao = os.path.splitext(nome_arquivo)[1].lower()

    categoria = "Outros"

    for pasta, extensoes in TIPOS_ARQUIVO.items():
        if extensao in extensoes:
            categoria = pasta
            break

    pasta_destino = criar_pasta(categoria)

    data_hoje = datetime.now().strftime("%Y-%m-%d")
    novo_nome = f"{data_hoje}_{nome_arquivo}"

    destino_final = os.path.join(pasta_destino, novo_nome)

    contador = 1

    while os.path.exists(destino_final):
        nome_sem_ext = os.path.splitext(nome_arquivo)[0]
        ext = os.path.splitext(nome_arquivo)[1]

        novo_nome = f"{data_hoje}_{nome_sem_ext}_{contador}{ext}"
        destino_final = os.path.join(pasta_destino, novo_nome)

        contador += 1

    try:
        time.sleep(1)

        shutil.move(caminho_arquivo, destino_final)

        print(f"✅ {nome_arquivo} → {categoria}")

    except Exception as erro:
        print(f"❌ Erro ao mover {nome_arquivo}: {erro}")


class MonitorDownloads(FileSystemEventHandler):

    def on_created(self, event):

        if not event.is_directory:
            mover_arquivo(event.src_path)


observer = Observer()
observer.schedule(MonitorDownloads(), PASTA_MONITORADA, recursive=False)
def organizar_pasta_existente():
    print("🔄 Organizando arquivos já existentes...")

    for arquivo in os.listdir(PASTA_MONITORADA):
        caminho = os.path.join(PASTA_MONITORADA, arquivo)

        # evita mexer em pastas
        if os.path.isdir(caminho):
            continue

        mover_arquivo(caminho)


organizar_pasta_existente()

observer.start()

print("🚀 Minduim está Monitorando seus Downloads automaticamente...")
print("Pressione CTRL + C para parar.")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    observer.stop()

observer.join()