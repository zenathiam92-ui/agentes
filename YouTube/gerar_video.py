#!/usr/bin/env python3
"""
🎬 AUTOMATION SCRIPT - YouTube Video Generator
Gerador Automático de Vídeo para YouTube
"""

import os
import sys
import time
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
import subprocess

# Configurações
OUTPUT_DIR = "/workspace/project/YouTube"
VIDEO_OUTPUT = f"{OUTPUT_DIR}/video_final.mp4"
ASSETS_DIR = f"{OUTPUT_DIR}/assets"

# Cores
COLORS = {
    'primary': (230, 0, 0),      # Vermelho YouTube
    'secondary': (255, 255, 255), # Branco
    'accent': (0, 0, 0),          # Preto
    'text': (255, 255, 255),      # Branco
    'bg_dark': (30, 30, 30),      # Cinza escuro
    'chatgpt': (16, 163, 74),     # Verde ChatGPT
    'claude': (200, 130, 60),     # Laranja Claude
    'gemini': (30, 30, 50),       # Azul Gemini
}

# Roteiro completo
ROTEIRO = """
INTRO: Salve, pessoal! Hoje vou comparar as três IAs mais poderosas do mercado: ChatGPT, Claude e Gemini. Testei cada uma por semanas e vou te mostrar qual vale mais a pena em 2025!

VISÃO GERAL: ChatGPT, da OpenAI, é o mais popular e começou toda essa revolução das IAs. Gemini, do Google, tem integração nativa com Google Docs e Drive. Claude, da Anthropic, é o queridinho dos programadores e escritores, conhecido por seguir instruções ao pé da letra.

CODING: Para programação, o Claude foi impressionante! O código que ele gerou estava limpo, bem documentado, e quase não precisei fazer ajustes. ChatGPT entregou rápido mas com alguns bugs. Gemini teve boa relação custo-benefício.

ESCRITA: Para escrita, o Claude manteve melhor meu tom de voz. O texto parecia que eu tinha escrito, não uma máquina. ChatGPT é ótimo para brainstorming rápido, e Gemini integra bem com Google Docs.

PESQUISA: Para pesquisa, ChatGPT é o mais rápido. Mas às vezes inventa fontes! Claude é mais honesto sobre limitações. Gemini conecta direto com Google Search e dá fontes verificáveis.

PREÇOS: Todos têm versões gratuitas! Planos pagos ficam em torno de 85 a 100 reais por mês. Gemini Advanced é o mais barato, cerca de 85 reais. Vale a pena pelo custo-benefício!

VEREDITO: Minha conclusão? Para programação e escrita, use Claude. Para pesquisa rápida, ChatGPT. Para economia e integração Google, Gemini. Todas têm versão gratuita, então teste hoje!

FIM: Se esse vídeo te ajudou, deixa o like, se inscreve no canal e ativa o sininho. Me conta nos comentários qual IA você usa! Valeu, pessoal!
"""

def create_directory():
    """Cria diretórios necessários"""
    os.makedirs(ASSETS_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"✅ Diretórios criados em {OUTPUT_DIR}")

def create_thumbnail():
    """Cria thumbnail profissional"""
    print("🎨 Gerando thumbnail...")
    
    # Dimensões YouTube: 1280x720
    img = Image.new('RGB', (1280, 720), COLORS['bg_dark'])
    draw = ImageDraw.Draw(img)
    
    # Gradiente de fundo
    for i in range(720):
        alpha = int(255 * (1 - i/720))
        color = (30 + i//10, 20 + i//15, 50 + i//10)
        draw.line([(0, i), (1280, i)], fill=color)
    
    # Título principal
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 60)
        font_medium = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
    except:
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Texto título
    draw.text((640, 200), "CHATGPT vs CLAUDE vs GEMINI", 
               font=font_large, fill=COLORS['text'], anchor="mm")
    
    draw.text((640, 300), "QUAL VENCE EM 2025?", 
               font=font_medium, fill=COLORS['primary'], anchor="mm")
    
    # Logos das IAs (círculos coloridos)
    # ChatGPT
    draw.ellipse([340, 400, 480, 540], fill=COLORS['chatgpt'])
    draw.text((410, 470), "ChatGPT", font=font_small, fill=COLORS['text'], anchor="mm")
    
    # VS
    draw.text((640, 470), "VS", font=font_small, fill=COLORS['text'], anchor="mm")
    
    # Claude
    draw.ellipse([540, 400, 680, 540], fill=COLORS['claude'])
    draw.text((610, 470), "Claude", font=font_small, fill=COLORS['text'], anchor="mm")
    
    # Gemini
    draw.ellipse([740, 400, 880, 540], fill=COLORS['gemini'])
    draw.text((810, 470), "Gemini", font=font_small, fill=COLORS['text'], anchor="mm")
    
    # Badge
    draw.rounded_rectangle([500, 580, 780, 640], radius=20, fill=COLORS['primary'])
    draw.text((640, 610), "🏆 COMPARAÇÃO COMPLETA", font=font_small, fill=COLORS['text'], anchor="mm")
    
    # Salvar thumbnail
    thumbnail_path = f"{OUTPUT_DIR}/thumbnail.jpg"
    img.save(thumbnail_path, "JPEG", quality=95)
    print(f"✅ Thumbnail salva em {thumbnail_path}")
    return thumbnail_path

def create_slides():
    """Cria slides para o vídeo"""
    print("🎬 Gerando slides...")
    
    slides = []
    
    sections = [
        {
            "title": "CHATGPT vs CLAUDE vs GEMINI",
            "subtitle": "Qual é a Melhor IA em 2025?",
            "bg_color": COLORS['bg_dark'],
            "icon": "🏆"
        },
        {
            "title": "VISÃO GERAL",
            "subtitle": "Conheça as 3 IAs",
            "bg_color": (20, 40, 60),
            "icon": "👀"
        },
        {
            "title": "💻 PROGRAMAÇÃO",
            "subtitle": "Claude é o melhor para código!",
            "bg_color": COLORS['claude'],
            "icon": "💻"
        },
        {
            "title": "✍️ ESCRITA",
            "subtitle": "Claude mantém seu estilo",
            "bg_color": COLORS['chatgpt'],
            "icon": "✍️"
        },
        {
            "title": "🔬 PESQUISA",
            "subtitle": "Cada uma tem seu ponto forte",
            "bg_color": COLORS['gemini'],
            "icon": "🔬"
        },
        {
            "title": "💰 PREÇOS",
            "subtitle": "Todas têm versão gratuita!",
            "bg_color": (50, 50, 50),
            "icon": "💰"
        },
        {
            "title": "🏆 VEREDITO",
            "subtitle": "Minha recomendação final",
            "bg_color": COLORS['primary'],
            "icon": "🏆"
        },
        {
            "title": "✅ INSCREVA-SE!",
            "subtitle": "Like, subscribe e ative o sininho!",
            "bg_color": (0, 100, 0),
            "icon": "❤️"
        }
    ]
    
    for i, section in enumerate(sections):
        img = Image.new('RGB', (1920, 1080), section['bg_color'])
        draw = ImageDraw.Draw(img)
        
        # Adicionar gradiente
        for y in range(1080):
            alpha = int(100 * (1 - abs(y - 540)/540))
            color = tuple(max(0, min(255, c + alpha)) for c in section['bg_color'])
            draw.line([(0, y), (1920, y)], fill=color)
        
        try:
            font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 80)
            font_subtitle = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 50)
        except:
            font_title = ImageFont.load_default()
            font_subtitle = ImageFont.load_default()
        
        # Ícone
        draw.text((960, 300), section['icon'], font=font_title, fill=COLORS['text'], anchor="mm")
        
        # Título
        draw.text((960, 500), section['title'], font=font_title, fill=COLORS['text'], anchor="mm")
        
        # Subtítulo
        draw.text((960, 650), section['subtitle'], font=font_subtitle, fill=(200, 200, 200), anchor="mm")
        
        # Número do slide
        draw.text((960, 950), f"{i+1}/{len(sections)}", font=font_subtitle, fill=(150, 150, 150), anchor="mm")
        
        # Salvar slide
        slide_path = f"{ASSETS_DIR}/slide_{i:02d}.png"
        img.save(slide_path, "PNG")
        slides.append(slide_path)
        print(f"   Slide {i+1}/{len(sections)}: {section['title']}")
    
    print(f"✅ {len(slides)} slides gerados")
    return slides

def generate_audio():
    """Gera áudio com gTTS"""
    print("🎙️ Gerando áudio com voz sintética...")
    
    audio_file = f"{OUTPUT_DIR}/narration.mp3"
    
    # Texto em português
    text = """
    Salve, pessoal! Sejam muito bem-vindos ao canal!
    
    Hoje é dia de comparação pesada. Separei as três IAs mais poderosas do mercado: ChatGPT, da OpenAI, Gemini, do Google, e Claude, da Anthropic.
    
    Testei cada uma por semanas. Codificação, escrita, pesquisa, tudo. E o resultado? Surpreendeu até mim.
    
    Primeiro, vamos entender o cenário.
    
    ChatGPT é o mais popular. Foi ele que começou essa revolução das inteligências artificiais. Gratuito para usar, mas o plano Plus custa cerca de cem reais por mês e dá acesso ao modelo mais poderoso.
    
    Gemini, antigamente conhecido como Bard, é a aposta do Google. Ele tem integração nativa com Google Docs, Sheets e Drive. Se você vive no ecossistema Google, essa é uma grande vantagem.
    
    Claude, da Anthropic, é o mais novo queridinho. Especialmente entre programadores e escritores. Ele é conhecido por seguir instruções ao pé da letra e manter um tom de voz consistente.
    
    Agora, qual deles realmente entrega mais no dia a dia? Vou te mostrar na prática!
    
    Vamos começar pelo que muitos de vocês vieram aqui querendo saber: programação.
    
    Eu dei o mesmo desafio para as três IAs. Pedi para criar um jogo completo, do zero.
    
    ChatGPT entregou rápido, mas o código tinha alguns bugs que precisei corrigir manualmente.
    
    Gemini foi interessante. O código ficou bem organizado, e o melhor, custou menos da metade.
    
    Claude foi outro nível. Ele não só criou o jogo como anteciou problemas que eu teria no futuro. O código estava limpo, bem documentado, e quase não precisei fazer ajustes.
    
    Se você é desenvolvedor, eu recomendo muito o Claude. A qualidade do código é impressionante. Agora, se você quer economia sem sacrificar qualidade, o Gemini é uma opção incrível.
    
    Agora vamos para o teste que eu mais uso no dia a dia: escrita.
    
    Eu pedi para cada IA escrever um texto profissional. E aqui foi onde eu vi uma diferença enorme.
    
    ChatGPT escreveu rápido, como esperado. Mas o texto era genérico. Bom para brainstorming, mas precisava de muita edição.
    
    Gemini integrou bem com meus documentos do Google. Útil se você já usa Workspace.
    
    Claude me entendeu. Eu dei o contexto do meu trabalho, do meu público. E o que ele entregou? Um texto que parecia que eu tinha escrito. Não precisava de quase nenhuma edição.
    
    Para criação de conteúdo, blogs, textos profissionais, o Claude é imbatível em manter a sua voz. O ChatGPT é ótimo para gerar ideias rapidamente. E o Gemini, se você já está no Google, a integração facilita muito.
    
    Agora o teste que muita gente me pede: pesquisa.
    
    Eu fiz a mesma pergunta para as três: quais são as melhores práticas de inteligência artificial em 2025?
    
    ChatGPT respondeu rápido, como sempre. Mas ele incluiu algumas fontes que eu não consegui verificar. Cuidado com isso!
    
    Claude foi mais honesto. Ele disse claramente quando não tinha certeza de alguma informação e me deu links para verificar. Isso é muito importante para quem trabalha com conteúdo.
    
    Gemini conectou direto com o Google Search e me deu fontes reais, com links verificáveis.
    
    Para pesquisa rápida e casual, o ChatGPT vence na velocidade. Para pesquisa séria com fontes confiáveis, Gemini ou Claude.
    
    Agora vamos falar do que realmente importa: quanto você vai gastar.
    
    Todas as três têm versões gratuitas. Para quem está começando, isso já é mais do que suficiente.
    
    Planos pagos ficam em torno de oitenta e cinco a cem reais por mês. Gemini Advanced é o mais barato, aproximadamente oitenta e cinco reais. Excelente custo-benefício.
    
    Aqui vai uma dica: muitas vezes dá para conseguir descontos usando links de cupom. Deixei vários links com desconto na descrição do vídeo.
    
    Chegou a hora da verdade. Qual IA vence?
    
    Para programadores e desenvolvedores: Claude. Simples assim. A qualidade do código é incomparável.
    
    Para escritores e marqueteiros: Também recomendo o Claude. Ele mantém seu estilo e precisa de menos edição.
    
    Para pesquisadores: Depende. Se quer velocidade, ChatGPT. Se quer fontes confiáveis, Gemini.
    
    Para quem já usa Google: Gemini Advanced. A integração compensa.
    
    Para quem quer economia: Gemini também. Melhor custo-benefício.
    
    Para criação multimodal, imagens e vídeos: ChatGPT ou Gemini. Ambos têm geradores de imagem embutidos.
    
    Olha, a verdade é simples: não existe uma IA perfeita para todos. Existe a IA perfeita para cada trabalho.
    
    E o melhor de tudo? Todas têm versões gratuitas. Então você pode testar cada uma hoje e decidir qual se encaixa melhor na sua rotina.
    
    Deixei links com vantagens e descontos exclusivos na descrição. Confere lá!
    
    Galera, se esse vídeo te ajudou de alguma forma, deixa aquele like maroto. Isso ajuda demais o canal a crescer!
    
    Se você ainda não é inscrito, clica no botão vermelho aqui embaixo. É de graça e você não perde nenhum conteúdo.
    
    Ativa o sininho para receber notificações. Toda semana tem vídeo novo com dicas de produtividade e tecnologia.
    
    Me conta aqui nos comentários: qual IA você usa no dia a dia? ChatGPT, Claude, Gemini ou outra? Eu quero saber! Vamos trocar ideia.
    
    Um abraço enorme e nos vemos no próximo vídeo. Valeu, pessoal!
    """
    
    # Gerar áudio com gTTS (voz em português do Brasil)
    tts = gTTS(text=text, lang='pt', slow=False)
    tts.save(audio_file)
    
    print(f"✅ Áudio gerado em {audio_file}")
    return audio_file

def create_video_simple():
    """Cria um slideshow em vídeo simples (fallback)"""
    print("📹 Gerando slideshow em vídeo...")
    
    # Esta função cria um slideshow simples
    # O ideal seria usar moviepy + ffmpeg, mas sem ffmpeg vamos criar um placeholder
    
    slides = create_slides()
    audio = generate_audio()
    
    print("\n" + "="*60)
    print("📁 ARQUIVOS GERADOS:")
    print("="*60)
    print(f"   📸 Thumbnail: {OUTPUT_DIR}/thumbnail.jpg")
    print(f"   🖼️  Slides: {len(slides)} imagens em {ASSETS_DIR}/")
    print(f"   🎙️  Áudio: {audio}")
    print("="*60)
    print("\n⚠️  NOTA: Para criar o vídeo final, você precisa de ffmpeg.")
    print("   Alternativas:")
    print("   1. Use o InVideo AI: https://ai.invideo.io")
    print("   2. Use o CapCut online: https://www.capcut.com")
    print("   3. Use o Canva: https://www.canva.com")
    print("\n   Os slides e áudio estão prontos para usar!")
    print("="*60)
    
    return True

def main():
    """Função principal"""
    print("\n" + "="*60)
    print("🎬 YOUTUBE VIDEO GENERATOR - AUTOMATION")
    print("   Gerador Automático de Vídeo para YouTube")
    print("="*60 + "\n")
    
    start_time = time.time()
    
    # 1. Criar diretórios
    create_directory()
    
    # 2. Gerar thumbnail
    thumbnail = create_thumbnail()
    
    # 3. Gerar slides
    slides = create_slides()
    
    # 4. Gerar áudio
    audio = generate_audio()
    
    # 5. Resumo
    elapsed = time.time() - start_time
    
    print("\n" + "="*60)
    print("✅ AUTOMAÇÃO CONCLUÍDA!")
    print(f"   Tempo total: {elapsed:.1f} segundos")
    print("="*60)
    print("\n📁 ARQUIVOS PRONTOS:")
    print(f"   📸 Thumbnail: {OUTPUT_DIR}/thumbnail.jpg")
    print(f"   🖼️  Slides: {len(slides)} imagens")
    print(f"   🎙️  Narração: {audio}")
    print("="*60)
    print("\n🚀 PRÓXIMOS PASSOS:")
    print("   1. Abra os slides e áudio gerados")
    print("   2. Use InVideo AI (ai.invideo.io) para combinar")
    print("   3. Ou use CapCut/Canva para editar")
    print("   4. Publique no YouTube com o SEO do relatório!")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
