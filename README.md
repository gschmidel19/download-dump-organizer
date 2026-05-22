# 📁 Organizador Automático de Downloads

Um script em Python que monitora automaticamente a pasta de Downloads e organiza arquivos em categorias como imagens, PDFs, documentos e instaladores.

---

## 🚀 Funcionalidades

- Monitoramento automático da pasta Downloads
- Organização de arquivos por tipo
- Execução em segundo plano
- Compatível com qualquer usuário Windows
- Versão empacotada em `.exe` com PyInstaller

---

## 🧠 Como funciona

O sistema identifica novos arquivos na pasta Downloads e os move automaticamente para subpastas como:

- 📄 PDFs
- 🖼️ Imagens
- 📦 Instaladores
- 📁 Outros

---

## 📂 Estrutura do projeto
src/
monitor.py


---

## ▶️ Como executar

### Rodando com Python:

```bash
python src/monitor.py
Gerando executável:
python -m PyInstaller --onefile src/monitor.py

O executável será gerado em:

dist/monitor.exe
⚙️ Tecnologias usadas
Python 3
os / pathlib
PyInstaller
💡 Melhorias futuras
Interface gráfica (GUI)
Configuração via JSON
Logs detalhados
Execução em background
Ícone personalizado para o .exe
👨‍💻 Autor

Projeto desenvolvido como prática de automação e manipulação de arquivos com Python.