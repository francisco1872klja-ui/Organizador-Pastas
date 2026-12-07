import os

class OrganizadorArquivo:
    """Classe para organizar arquivos da pasta Downloads, movendo cada um
    para sua respectiva pasta nativa do sistema com base na extensão.
    """

    pastas = {
    "Pictures": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", 
        ".svg", ".webp", ".ico", ".tiff", ".heic"
    ],
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".rtf", 
        ".odt", ".xls", ".xlsx", ".csv", ".ppt", ".pptx"
    ],
    "Videos": [
        ".mp4", ".mkv", ".avi", ".mov", ".wmv", 
        ".flv", ".webm", ".m4v"
    ],
    "Music": [
        ".mp3", ".wav", ".aac", ".flac", ".ogg", 
        ".wma", ".m4a"
    ],
}

    def __init__(self) -> None:
        #Atributos guardando caminho do pc EX: 'C:\Users\SEU COMPUTADOR\' e abrindo a pasta Downloads
        self.__caminho_do_pc = os.path.expanduser("~")
        self._arquivos_download = self.__abrir_download()

    def __abrir_download(self):
        try:
            arquivo = os.listdir(os.path.join(self.__caminho_do_pc,"Downloads"))
            return arquivo
        
        except FileNotFoundError:
            print("O arquivo não existe")
            return None
    
    def mover_arquivos(self):
        """Move os arquivos da pasta Downloads para as pastas correspondentes,
        tratando possíveis conflitos de nomes duplicados.
        """
        if self._arquivos_download:
            try:
                #Anda os arquivos da pasta Downloads se tiver algo
                for arquivo in self._arquivos_download:
                    #Separa o nome da extensão
                    nome, extensao = os.path.splitext(arquivo)

                    for tipo_arquivo in self.pastas.keys():
                        #Anda o atributo pasta pelas keys validando se a extensão do arquivo está dentro da lista.
                        if extensao in self.pastas[tipo_arquivo]:
                            #Abre a pasta do tipo de arquivo para validar se já tem um arquivo com esse nome
                            arquivos_verificacao = os.listdir(os.path.join(self.__caminho_do_pc,tipo_arquivo))

                            caminho_original = os.path.join(self.__caminho_do_pc,f"Downloads\\{nome + extensao}")
                            caminho_destinado = os.path.join(self.__caminho_do_pc,tipo_arquivo)

                            #Se não tiver um arquivo com o msm nome move o arquivo para dentro
                            if not (nome + extensao) in arquivos_verificacao:
                                os.rename(caminho_original,caminho_destinado + f"\\{nome + extensao}")
                                break

                            #Se não usa o metodo para contar quantos arquivos já tem esse nome
                            else:
                                numero = self.__arquivos_existentes(arquivos_verificacao, nome)
                                os.rename(caminho_original,caminho_destinado + f"\\{nome + f'({numero})' + extensao}")
                                break

                        else:
                            continue
                print("Arquivos movidos!!")
                    
            except Exception as erro:
                print(f"O erro foi {erro} da excessão {type(erro)}!!")

    def __arquivos_existentes(self, pasta:list, nome:str) -> int:
        """Conta quantos arquivos na pasta de destino começam com o mesmo nome base."""
        cont = 0
        for arquivo in pasta:
            if arquivo.startswith(nome):
                cont += 1

        return cont
