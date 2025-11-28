import os
import time
import instaloader
from pathlib import Path
from urllib.parse import urlparse

# Configuração do instaloader
L = instaloader.Instaloader(
    download_pictures=False,
    download_video_thumbnails=False,
    download_geotags=False,
    download_comments=False,
    save_metadata=False,
    compress_json=False,
    post_metadata_txt_pattern="",  # Desativa a criação de arquivos .txt
    storyitem_metadata_txt_pattern=""  # Desativa a criação de arquivos .txt para stories
)

# Configuração de diretório para salvar os vídeos
OUTPUT_FOLDER = "videos_baixados"

def get_shortcode_from_url(url):
    """Extrai o shortcode de uma URL do Instagram"""
    parsed = urlparse(url)
    if not parsed.netloc.endswith('instagram.com'):
        return None
    
    # Extrair o caminho e remover barras iniciais/finais
    path = parsed.path.strip('/')
    
    # O shortcode é geralmente a última parte do caminho
    parts = path.split('/')
    for part in reversed(parts):
        if part and not part.startswith('@') and not part.startswith('p/'):
            return part
    return None

def download_video(instagram_url, output_folder=OUTPUT_FOLDER):
    """
    Baixa um vídeo do Instagram usando a biblioteca instaloader
    
    Args:
        instagram_url (str): URL do vídeo do Instagram
        output_folder (str): Pasta onde salvar os vídeos
    """
    try:
        print(f"[INFO] Processando: {instagram_url}")
        
        # Extrair o shortcode da URL
        shortcode = get_shortcode_from_url(instagram_url)
        if not shortcode:
            print("[ERRO] Não foi possível extrair o código do post da URL")
            return False
        
        print(f"[INFO] Baixando vídeo com shortcode: {shortcode}")
        
        # Criar pasta de saída se não existir
        Path(output_folder).mkdir(parents=True, exist_ok=True)
        
        # Configurar o instaloader
        L.dirname_pattern = output_folder
        L.download_pictures = False
        L.download_video_thumbnails = False
        L.download_geotags = False
        L.download_comments = False
        L.save_metadata = False
        L.compress_json = False
        
        # Baixar o post
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        
        # Verificar se é um vídeo
        if not post.is_video:
            print("[ERRO] O post não contém um vídeo")
            return False
        
        # Baixar o vídeo
        L.download_post(post, target=output_folder)
        print("[SUCESSO] Download concluído!")
        return True
            
    except instaloader.exceptions.InstaloaderException as e:
        print(f"[ERRO] Erro ao baixar o vídeo: {str(e)}")
        return False
    except Exception as e:
        print(f"[ERRO] Erro inesperado: {str(e)}")
        return False


def download_multiple_videos(links_file="links.txt", output_folder=OUTPUT_FOLDER):
    """
    Baixa múltiplos vídeos a partir de um arquivo com links
    
    Args:
        links_file (str): Arquivo com os links (um por linha)
        output_folder (str): Pasta onde salvar os vídeos
    """
    
    if not os.path.exists(links_file):
        print(f"[ERRO] Arquivo '{links_file}' não encontrado!")
        print(f"[INFO] Crie um arquivo '{links_file}' com os links dos vídeos (um por linha)")
        return
    
    # Ler links (usando utf-8-sig para lidar com BOM se existir)
    with open(links_file, "r", encoding="utf-8-sig") as f:
        links = [line.strip() for line in f if line.strip() and not line.startswith('\ufeff')]
    
    if not links:
        print(f"[ERRO] Nenhum link encontrado em '{links_file}'")
        return
    
    print(f"[INFO] Total de vídeos para baixar: {len(links)}")
    print(f"[INFO] Salvando em: {output_folder}")
    print("[AVISO] Este processo pode demorar um pouco, por favor aguarde...\n")
    
    sucesso = 0
    erro = 0
    
    for i, link in enumerate(links, 1):
        print(f"\n[INFO] Processando vídeo {i} de {len(links)}")
        
        if download_video(link, output_folder):
            sucesso += 1
        else:
            erro += 1
        
        # Pequena pausa entre downloads para evitar bloqueio
        if i < len(links):
            print("\n[INFO] Aguardando 5 segundos antes do próximo download...")
            time.sleep(5)
    
    print(f"\n{'='*50}")
    print(f"[SUCESSO] Downloads concluídos: {sucesso}")
    print(f"[ERRO] Falhas: {erro}")
    print(f"[INFO] Os vídeos foram salvos em: {os.path.abspath(output_folder)}")
    print(f"{'='*50}")


if __name__ == "__main__":
    print("Instagram Video Downloader")
    print("="*50)
    print("Este script baixa vídeos públicos do Instagram")
    print("Certifique-se de que os links no arquivo links.txt são válidos\n")
    
    # Configurar a codificação para UTF-8 no Windows
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='ignore')
    
    # Usar arquivo links.txt
    download_multiple_videos("links.txt")
