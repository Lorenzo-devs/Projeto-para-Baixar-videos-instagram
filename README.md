# 🎥 Instagram Video Downloader

Script para baixar vídeos do Instagram automaticamente.

## 📋 Como Usar

### 1. Instalar dependências

```bash
pip install requests
```

### 2. Preparar os links

- Abra o arquivo `links.txt`
- Cole os links dos vídeos do Instagram (um por linha)
- Salve o arquivo

Exemplo:

```
https://www.instagram.com/reel/ABC123/
https://www.instagram.com/reel/DEF456/
https://www.instagram.com/p/GHI789/
```

### 3. Executar o script

```bash
python download_videos.py
```

## 📁 Resultado

Os vídeos serão salvos na pasta `videos_baixados/`

## ⚙️ Configurações

Se quiser mudar a pasta de saída, edite a última linha do script:

```python
download_multiple_videos("links.txt", "sua_pasta_aqui")
```

## ⏱️ Velocidade

- Pausa de 2 segundos entre downloads (para não sobrecarregar)
- Você pode ajustar em: `time.sleep(2)`

## ✅ Pronto!

Copie os links das DMs para `links.txt` e execute o script.
