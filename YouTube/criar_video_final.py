#!/usr/bin/env python3
"""
🎬 SCRIPT DE AUTOMAÇÃO COMPLETO
Combina slides + áudio em vídeo
"""

import os
import sys

# Verificar dependências
def check_dependencies():
    print("🔍 Verificando dependências...")
    
    deps = {
        'moviepy': False,
        'PIL': False,
        'gtts': False,
    }
    
    try:
        from moviepy.editor import VideoFileClip, ImageClip, concatenate_videoclips
        deps['moviepy'] = True
    except:
        pass
    
    try:
        from PIL import Image
        deps['PIL'] = True
    except:
        pass
    
    try:
        from gtts import gTTS
        deps['gtts'] = True
    except:
        pass
    
    print("   moviepy:", "✅" if deps['moviepy'] else "❌")
    print("   PIL:", "✅" if deps['PIL'] else "❌")
    print("   gTTS:", "✅" if deps['gtts'] else "❌")
    
    return deps['moviepy'] and deps['PIL']

def create_video_with_moviepy():
    """Cria vídeo usando moviepy"""
    try:
        from moviepy.editor import (
            VideoFileClip, ImageClip, concatenate_videoclips, 
            AudioFileClip, CompositeVideoClip, ColorClip
        )
        import numpy as np
        from PIL import Image
        import os
        
        OUTPUT_DIR = "/workspace/project/YouTube"
        ASSETS_DIR = f"{OUTPUT_DIR}/assets"
        
        print("\n🎬 Criando vídeo com MoviePy...")
        
        # Carregar slides
        slides = sorted([f for f in os.listdir(ASSETS_DIR) if f.endswith('.png')])
        
        # Carregar áudio
        audio_path = f"{OUTPUT_DIR}/narration.mp3"
        if not os.path.exists(audio_path):
            print("❌ Áudio não encontrado!")
            return False
        
        audio = AudioFileClip(audio_path)
        audio_duration = audio.duration
        
        print(f"   Duração do áudio: {audio_duration:.1f} segundos")
        print(f"   Slides encontrados: {len(slides)}")
        
        # Criar clipes de imagem para cada slide
        clips = []
        slide_duration = audio_duration / len(slides)
        
        for i, slide in enumerate(slides):
            slide_path = os.path.join(ASSETS_DIR, slide)
            print(f"   Processando slide {i+1}/{len(slides)}...")
            
            # Carregar imagem
            img = Image.open(slide_path)
            img_array = np.array(img)
            
            # Criar clip de imagem
            clip = ImageClip(img_array).set_duration(slide_duration)
            clips.append(clip)
        
        # Concatenar todos os clips
        print("   Concatenando clips...")
        video = concatenate_videoclips(clips, method="compose")
        
        # Adicionar áudio
        print("   Adicionando áudio...")
        video = video.set_audio(audio)
        
        # Salvar vídeo
        output_path = f"{OUTPUT_DIR}/video_final.mp4"
        print(f"   Salvando em {output_path}...")
        video.write_videofile(
            output_path, 
            fps=24, 
            codec='libx264',
            audio_codec='aac',
            bitrate='8000k',
            threads=4
        )
        
        print(f"\n✅ VÍDEO CRIADO COM SUCESSO!")
        print(f"📁 Arquivo: {output_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar vídeo: {e}")
        return False

def create_video_invideo():
    """Redireciona para InVideo AI"""
    print("\n" + "="*60)
    print("🎬 CRIAÇÃO DE VÍDEO VIA INVIDEO AI")
    print("="*60)
    print("""
    Como não temos ffmpeg instalado neste ambiente,
    você pode criar o vídeo facilmente usando:
    
    1. INVIDEO AI (Recomendado):
       ➜ https://ai.invideo.io/signup
       
       Depois de cadastrar:
       ➜ Selecione "AI Video Generator"
       ➜ Cole o prompt:
       
---
Crie um vídeo de 10 minutos sobre "ChatGPT vs Claude vs Gemini - 
Qual é a Melhor IA em 2025?". Idioma: Português do Brasil.
Formato: YouTube. Tom: Educativo e motivacional.

Estrutura:
1. Introdução empolgante
2. Visão geral das 3 IAs  
3. Comparação de programação
4. Comparação de escrita
5. Comparação de pesquisa
6. Comparação de preços
7. Veredito final
8. CTA para inscrição
---

    2. CAPCUT ONLINE (Alternativa):
       ➜ https://www.capcut.com/editor
        
       ➜ Importe os slides de /workspace/project/YouTube/assets/
       ➜ Importe o áudio de /workspace/project/YouTube/narration.mp3
       ➜ Sincronize áudio com slides
       ➜ Exporte em 1080p

    3. CANVA (Mais fácil):
       ➜ https://www.canva.com
        
       ➜ Crie um vídeo do zero
       ➜ Use os slides como参考
       ➜ Adicione o áudio
    """)
    print("="*60)
    return False

def main():
    print("\n" + "="*60)
    print("🎬 YOUTUBE VIDEO CREATOR - AUTO COMPLETO")
    print("="*60 + "\n")
    
    # Verificar se consegue criar o vídeo
    if check_dependencies():
        print("\n✅ Dependências OK! Tentando criar vídeo...")
        success = create_video_with_moviepy()
        if not success:
            create_video_invideo()
    else:
        create_video_invideo()
    
    # Mostrar resumo final
    print("\n" + "="*60)
    print("📁 RESUMO DOS ARQUIVOS GERADOS:")
    print("="*60)
    print("""
    /workspace/project/YouTube/
    ├── 📸 thumbnail.jpg          - Thumbnail pronta para YouTube
    ├── 📼 assets/
    │   ├── slide_00.png          - Introdução
    │   ├── slide_01.png          - Visão Geral
    │   ├── slide_02.png          - Programação
    │   ├── slide_03.png          - Escrita
    │   ├── slide_04.png          - Pesquisa
    │   ├── slide_05.png          - Preços
    │   ├── slide_06.png          - Veredito
    │   └── slide_07.png          - CTA Final
    ├── 🎙️ narration.mp3         - Narração em português
    ├── 📝 ROTEIRO_VIDEO_10MIN.txt
    ├── 📊 RELATORIO_ESTRATEGICO_YOUTUBE.md
    ├── 🏷️ PROMPT_INVIDEO.md      - Prompt para InVideo
    └── 📋 CHECKLIST_PUBLICACAO.md
    """)
    print("="*60)
    print("\n🚀 PRÓXIMO PASSO:")
    print("   Use o InVideo AI para combinar slides + áudio")
    print("   ➜ https://ai.invideo.io")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
