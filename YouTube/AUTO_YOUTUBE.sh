#!/bin/bash

# ================================================================
# 🎬 AUTOMAÇÃO COMPLETA - YOUTUBE VIDEO GENERATOR
# ================================================================
# Este script automatiza a criação de vídeos para YouTube
# ================================================================

set -e

echo "============================================================"
echo "🎬 YOUTUBE VIDEO GENERATOR - AUTOMAÇÃO COMPLETA"
echo "============================================================"
echo ""

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Diretórios
OUTPUT_DIR="/workspace/project/YouTube"
ASSETS_DIR="$OUTPUT_DIR/assets"

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python3 não encontrado!${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Python3 encontrado${NC}"

# Instalar dependências
echo ""
echo "📦 Instalando dependências..."
pip install --quiet Pillow gtts requests 2>/dev/null || pip3 install --quiet Pillow gtts requests 2>/dev/null

# Verificar ffmpeg
if command -v ffmpeg &> /dev/null; then
    echo -e "${GREEN}✅ ffmpeg encontrado${NC}"
    FFMPEG_AVAILABLE=true
else
    echo -e "${YELLOW}⚠️ ffmpeg não encontrado - usando método alternativo${NC}"
    FFMPEG_AVAILABLE=false
fi

# ================================================================
# PASSO 1: Gerar Thumbnail
# ================================================================
echo ""
echo -e "${BLUE}🎨 PASSO 1: Gerando Thumbnail...${NC}"

python3 << 'EOF'
import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = "/workspace/project/YouTube"
COLORS = {
    'primary': (230, 0, 0),
    'secondary': (255, 255, 255),
    'bg_dark': (30, 30, 30),
    'chatgpt': (16, 163, 74),
    'claude': (200, 130, 60),
    'gemini': (30, 30, 50),
}

img = Image.new('RGB', (1280, 720), COLORS['bg_dark'])
draw = ImageDraw.Draw(img)

try:
    font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 55)
    font_medium = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 35)
except:
    font_large = ImageFont.load_default()
    font_medium = ImageFont.load_default()

draw.text((640, 180), "CHATGPT vs CLAUDE vs GEMINI", font=font_large, fill=COLORS['secondary'], anchor="mm")
draw.text((640, 270), "QUAL VENCE EM 2025?", font=font_medium, fill=COLORS['primary'], anchor="mm")

# Logos das IAs
draw.ellipse([340, 350, 480, 490], fill=COLORS['chatgpt'])
draw.text((410, 420), "ChatGPT", font=font_medium, fill=(255,255,255), anchor="mm")
draw.text((640, 420), "VS", font=font_medium, fill=(255,255,255), anchor="mm")
draw.ellipse([540, 350, 680, 490], fill=COLORS['claude'])
draw.text((610, 420), "Claude", font=font_medium, fill=(255,255,255), anchor="mm")
draw.ellipse([740, 350, 880, 490], fill=COLORS['gemini'])
draw.text((810, 420), "Gemini", font=font_medium, fill=(255,255,255), anchor="mm")

draw.rounded_rectangle([480, 550, 800, 620], radius=20, fill=COLORS['primary'])
draw.text((640, 585), "🏆 COMPARAÇÃO COMPLETA 2025", font=font_medium, fill=(255,255,255), anchor="mm")

img.save(f"{OUTPUT_DIR}/thumbnail.jpg", "JPEG", quality=95)
print(f"✅ Thumbnail salva!")
EOF

# ================================================================
# PASSO 2: Gerar Slides
# ================================================================
echo ""
echo -e "${BLUE}🎬 PASSO 2: Gerando Slides...${NC}"

mkdir -p "$ASSETS_DIR"

python3 << 'EOF'
import os
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = "/workspace/project/YouTube/assets"

slides_data = [
    ("🏆 CHATGPT vs CLAUDE vs GEMINI", "Qual é a Melhor IA em 2025?", (30, 30, 30)),
    ("👀 VISÃO GERAL", "Conheça as 3 IAs", (20, 40, 60)),
    ("💻 PROGRAMAÇÃO", "Claude é o melhor para código!", (200, 130, 60)),
    ("✍️ ESCRITA", "Claude mantém seu estilo", (16, 163, 74)),
    ("🔬 PESQUISA", "Cada uma tem seu ponto forte", (30, 30, 50)),
    ("💰 PREÇOS", "Todas têm versão gratuita!", (50, 50, 50)),
    ("🏆 VEREDITO", "Minha recomendação final", (230, 0, 0)),
    ("✅ INSCREVA-SE!", "Like, subscribe e ative o sininho!", (0, 100, 0)),
]

try:
    font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 70)
    font_subtitle = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 45)
except:
    font_title = ImageFont.load_default()
    font_subtitle = ImageFont.load_default()

for i, (title, subtitle, bg_color) in enumerate(slides_data):
    img = Image.new('RGB', (1920, 1080), bg_color)
    draw = ImageDraw.Draw(img)
    
    draw.text((960, 400), title, font=font_title, fill=(255,255,255), anchor="mm")
    draw.text((960, 600), subtitle, font=font_subtitle, fill=(200,200,200), anchor="mm")
    draw.text((960, 900), f"{i+1}/{len(slides_data)}", font=font_subtitle, fill=(150,150,150), anchor="mm")
    
    img.save(f"{ASSETS_DIR}/slide_{i:02d}.png", "PNG")
    print(f"   Slide {i+1}/{len(slides_data)}: {title[:30]}...")

print(f"✅ {len(slides_data)} slides gerados!")
EOF

# ================================================================
# PASSO 3: Gerar Áudio
# ================================================================
echo ""
echo -e "${BLUE}🎙️ PASSO 3: Gerando Narração...${NC}"

python3 << 'EOF'
from gtts import gTTS

text = """
Salve, pessoal! Sejam muito bem-vindos ao canal! Hoje é dia de comparação pesada. Separei as três IAs mais poderosas do mercado: ChatGPT, da OpenAI, Gemini, do Google, e Claude, da Anthropic. Testei cada uma por semanas. Codificação, escrita, pesquisa, tudo. E o resultado? Surpreendeu até mim.

ChatGPT é o mais popular. Foi ele que começou essa revolução. Gratuito para usar, mas o plano Plus custa cerca de cem reais por mês. Gemini, do Google, tem integração nativa com Google Docs e Drive. Claude, da Anthropic, é o queridinho dos programadores e escritores, conhecido por seguir instruções ao pé da letra.

Para programação, o Claude foi impressionante! O código estava limpo, bem documentado, e quase não precisei fazer ajustes. ChatGPT entregou rápido mas com alguns bugs. Gemini teve boa relação custo-benefício.

Para escrita, o Claude manteve melhor meu tom de voz. ChatGPT é ótimo para brainstorming rápido, e Gemini integra bem com Google Docs.

Para pesquisa, ChatGPT é o mais rápido, mas às vezes inventa fontes! Claude é mais honesto. Gemini conecta direto com Google Search e dá fontes verificáveis.

Todos têm versões gratuitas! Planos pagos ficam em torno de oitenta e cinco a cem reais por mês. Gemini Advanced é o mais barato.

Minha conclusão? Para programação e escrita, use Claude. Para pesquisa rápida, ChatGPT. Para economia e integração Google, Gemini. Todas têm versão gratuita!

Se esse vídeo te ajudou, deixa o like, se inscreve no canal e ativa o sininho! Nos vemos no próximo vídeo! Valeu, pessoal!
"""

tts = gTTS(text=text, lang='pt', slow=False)
tts.save("/workspace/project/YouTube/narration.mp3")
print("✅ Narração gerada!")
EOF

# ================================================================
# RESULTADO FINAL
# ================================================================
echo ""
echo "============================================================"
echo -e "${GREEN}✅ AUTOMAÇÃO CONCLUÍDA COM SUCESSO!${NC}"
echo "============================================================"
echo ""
echo "📁 ARQUIVOS GERADOS:"
echo ""
echo "   📸 thumbnail.jpg"
echo "   🎙️ narration.mp3 (narração em português)"
echo "   🖼️  8 slides em assets/"
echo ""
echo "📍 Localização: /workspace/project/YouTube/"
echo ""
echo "============================================================"
echo "🚀 PRÓXIMOS PASSOS:"
echo "============================================================"
echo ""
echo "1️⃣  Use o InVideo AI (GRÁTIS):"
echo "    ➜ https://ai.invideo.io/signup"
echo ""
echo "2️⃣  Ou use CapCut Online:"
echo "    ➜ https://www.capcut.com/editor"
echo "    ➜ Importe os slides e o áudio"
echo "    ➜ Sincronize e exporte em 1080p"
echo ""
echo "3️⃣  Publique no YouTube com:"
echo "    ➜ Título: CHATGPT vs CLAUDE vs GEMINI - QUAL VENCE?"
echo "    ➜ Descrição do arquivo: RELATORIO_ESTRATEGICO_YOUTUBE.md"
echo "    ➜ Thumbnail: thumbnail.jpg"
echo "    ➜ Tags: chatgpt, claude, gemini, ia, inteligência artificial"
echo ""
echo "============================================================"
echo ""
echo "💡 DICA: Use os links de afiliado na descrição para monetizar!"
echo ""
