import os 
import pathlib as p
import shutil

def verifcar_caminho(caminho:str):
    caminho_path = p.Path(caminho)

    if os.path.exists(caminho_path):
        return caminho_path

    else:
        return False

def organizar_pasta(caminho:str):

    """Organiza uma pasta pelo caminho passado!!"""

    # Dicionario com as extensoes das pastas!
    extensoes_arquivos = {
    "texto_e_documentos": [
        ".txt",
        ".pdf",
        ".docx",
        ".odt",
        ".rtf"
    ],
    "imagens": [
        ".jpg",
        ".png",
        ".gif",
        ".svg",
        ".webp",
        ".bmp"
    ],
    "audio": [
        ".mp3",
        ".wav",
        ".flac",
        ".aac",
        ".ogg"
    ],
    "video": [
        ".mp4",
        ".mkv",
        ".avi",
        ".mov",
        ".webm"
    ],
    "codigo_e_programacao": [
        ".py",
        ".js",
        ".html",
        ".css",
        ".java",
        ".cpp",
        ".json"
    ],
    "compactados": [
        ".zip",
        ".rar",
        ".7z",
        ".tar",
        ".gz"
    ],
    "planilhas_e_dados": [
        ".xlsx",
        ".csv",
        ".ods",
        ".sql"
    ],
    "executaveis_e_sistema": [
        ".exe",
        ".msi",
        ".bat",
        ".sh",
        ".apk"
    ]
}

    #Valida se o caminho existe!
    caminho = verifcar_caminho(caminho)

    if caminho:
        #Le os arquivos do caminho!
        arquivos = os.listdir(caminho)

        #Percorre os arquivos
        for a in arquivos:
            #Separa o nome da extensão do arquivo como png
            _,extencao = os.path.splitext(a)

            #Percorre a Dict com as extensões pelas chaves como categorias
            for i in extensoes_arquivos.keys():

                #Verifica se a extenção está dentro de alguma categoria como imagens
                if extencao.lower() in extensoes_arquivos[i]:

                    #cria um caminho de destino com o nome do tipo do arquivo
                    caminho_destino = os.path.join(caminho,i)

                    #Salva o antigo caminho do arquivo
                    caminho_antigo = os.path.join(caminho,a)

                    #Verifica a pasta não existe se não existir cria uma no caminho destinado
                    if not os.path.exists(caminho_destino):
                        os.makedirs(caminho_destino,exist_ok=True)

                    #Move o arquivo para o destino!
                    shutil.move(caminho_antigo,caminho_destino)

        print("\nPasta organizada!\n")
