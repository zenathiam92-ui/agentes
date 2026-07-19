#!/usr/bin/env python3
"""
🤖 YOUTUBE COMMENT MONITOR BOT
Monitora e responde comentários automaticamente
"""

import time
import json
from datetime import datetime, timedelta
from pathlib import Path

# ================================================================
# CONFIGURAÇÕES DO BOT
# ================================================================

CONFIG = {
    "channel_id": "UCEKDqpXJB75rUd7wo_VhZgA",
    "check_interval": 300,  # 5 minutos
    "max_comments_per_run": 50,
    "auto_reply": True,
    "keywords_to_alert": ["problema", "erro", "bug", "sugestão", "ideia"],
}

# ================================================================
# TEMPLATES DE RESPOSTA
# ================================================================

RESPONSE_TEMPLATES = {
    # Comentários positivos
    "positive": [
        "Obrigado pelo feedback positivo! 🎉 Fico feliz que gostou!",
        "Que bom que apreciou o conteúdo! Inscreva-se para mais! 🚀",
        "Muito obrigado! Continue acompanhando o canal! ❤️",
        "Você é incrível! Obrigado pelo apoio! 😄",
    ],
    
    # Perguntas
    "question": [
        "Ótima pergunta! Responderei em breve em um vídeo específico! 👀",
        "Boa questão! Já estou preparando um vídeo sobre isso! 💡",
        "Pergunta inteligente! Vou abordar isso no próximo vídeo! 🎬",
        "Excelente dúvida! Pode esperar uma resposta completa em breve! 📝",
    ],
    
    # Críticas
    "negative": [
        "Agradecemos o feedback! Vamos melhorar! 🙏",
        "Lamentamos por isso. Pode nos enviar mais detalhes? 📧",
        "Obrigado por nos informar. Nossa equipe está trabalhando nisso! 🔧",
        "Apreciamos críticas construtivas. Vamos melhorar! 💪",
    ],
    
    # Pedidos de ajuda
    "help": [
        "Posso ajudar! Me envie uma mensagem privada! 💬",
        "Claro! Qualquer dúvida, deixe nos comentários! 😊",
        "Estou aqui para ajudar! Pergunte o que quiser! 🎯",
        "Ficamos felizes em ajudar! 💡",
    ],
    
    # Spammer/Irrelevante
    "spam": [
        "Obrigado pelo comentário! 😄",
    ],
}

# ================================================================
# DETECTOR DE SENTIMENTO
# ================================================================

class SentimentDetector:
    """Detector de sentimento para comentários"""
    
    def __init__(self):
        self.positive_words = [
            "amei", "adorei", "incrivel", "maravilhoso", "perfeito", 
            "melhor", "top", "legal", "bom", "ótimo", "parabens",
            "obrigado", "obrigada", "sucesso", "genial", "fantastico",
            "show", "maneiro", "destaque", "recomendo", "votlou"
        ]
        
        self.negative_words = [
            "pessimo", "horrivel", "ruim", "pior", "nunca", "odeio",
            "lixo", "perca", "tempo", "perdi", "nunca", "nada",
            "absurdo", "ridiculo", "vergonha", "fraude"
        ]
        
        self.question_words = [
            "como", "o que", "onde", "quando", "por que", "quem",
            "qual", "porque", "?", "ajuda", "duvida", "entender",
            "explicar", "funciona", "fazer"
        ]
        
        self.help_words = [
            "help", "ajuda", "nao consigo", "erro", "problema",
            "bug", "nao funciona", "como fazer", "tutorial"
        ]
    
    def detect(self, text: str) -> dict:
        """Detecta o tipo de comentário"""
        
        text_lower = text.lower()
        
        positive_count = sum(1 for word in self.positive_words if word in text_lower)
        negative_count = sum(1 for word in self.negative_words if word in text_lower)
        question_count = sum(1 for word in self.question_words if word in text_lower)
        help_count = sum(1 for word in self.help_words if word in text_lower)
        
        # Determina o tipo principal
        if positive_count > negative_count and positive_count > 0:
            sentiment = "positive"
        elif negative_count > 0:
            sentiment = "negative"
        elif question_count > 0:
            sentiment = "question"
        elif help_count > 0:
            sentiment = "help"
        else:
            sentiment = "positive"  # Default
        
        return {
            "sentiment": sentiment,
            "scores": {
                "positive": positive_count,
                "negative": negative_count,
                "question": question_count,
                "help": help_count
            },
            "confidence": max(positive_count, negative_count, question_count, help_count)
        }

# ================================================================
# COMMENT ANALYZER
# ================================================================

class CommentAnalyzer:
    """Analisador de comentários"""
    
    def __init__(self):
        self.sentiment = SentimentDetector()
        self.processed = set()
    
    def analyze_comment(self, comment: dict) -> dict:
        """Analisa um comentário"""
        
        comment_id = comment.get("id", "unknown")
        text = comment.get("text", "")
        
        # Verifica se já foi processado
        if comment_id in self.processed:
            return {"action": "skip", "reason": "already_processed"}
        
        # Detecta sentimento
        sentiment_data = self.sentiment.detect(text)
        
        # Verifica palavras-chave
        keywords_found = []
        for keyword in CONFIG["keywords_to_alert"]:
            if keyword.lower() in text.lower():
                keywords_found.append(keyword)
        
        # Gera resposta sugerida
        if sentiment_data["confidence"] > 0:
            templates = RESPONSE_TEMPLATES.get(sentiment_data["sentiment"], RESPONSE_TEMPLATES["positive"])
            suggested_response = templates[0]  # Pega o primeiro template
        else:
            suggested_response = None
        
        result = {
            "comment_id": comment_id,
            "author": comment.get("author", "Unknown"),
            "text": text[:100] + "..." if len(text) > 100 else text,
            "sentiment": sentiment_data,
            "keywords": keywords_found,
            "suggested_response": suggested_response,
            "requires_attention": len(keywords_found) > 0 or sentiment_data["sentiment"] in ["question", "help"],
            "priority": "high" if sentiment_data["sentiment"] in ["negative", "help"] else "normal"
        }
        
        # Marca como processado
        self.processed.add(comment_id)
        
        return result

# ================================================================
# COMMENT SIMULATOR (para demonstração)
# ================================================================

class CommentSimulator:
    """Simula comentários para demonstração"""
    
    def __init__(self):
        self.comments = [
            {"id": "c001", "author": "@usuario123", "text": "Amei o vídeo! Muito bem explicado! 🎉"},
            {"id": "c002", "author": "@techlover", "text": "Qual a melhor IA para iniciantes?"},
            {"id": "c003", "author": "@novouser", "text": "Péssima qualidade de áudio 😤"},
            {"id": "c004", "author": "@fã fiel", "text": "Parabéns pelo conteúdo! Melhor canal! ❤️"},
            {"id": "c005", "author": "@devmaster", "text": "Como usar o Claude para programação?"},
            {"id": "c006", "author": "@randomuser", "text": "Link de afiliados onde?"},
            {"id": "c007", "author": "@sugestor", "text": "Sugestão: façam um vídeo sobre Prompt Engineering!"},
            {"id": "c008", "author": "@inscrito_novo", "text": "Acabei de me inscrever! Conteúdo top!"},
        ]
    
    def get_new_comments(self) -> list:
        """Retorna novos comentários (simulado)"""
        return self.comments

# ================================================================
# MONITOR PRINCIPAL
# ================================================================

class CommentMonitor:
    """Monitor de comentários principal"""
    
    def __init__(self):
        self.analyzer = CommentAnalyzer()
        self.simulator = CommentSimulator()
        self.stats = {
            "total_processed": 0,
            "total_replied": 0,
            "high_priority": 0,
            "by_sentiment": {"positive": 0, "negative": 0, "question": 0, "help": 0}
        }
        self.log_file = Path("/workspace/project/YouTube/comment_log.json")
        self.comments_history = []
    
    def process_comments(self) -> dict:
        """Processa comentários novos"""
        
        print("\n" + "="*60)
        print("🤖 COMMENT MONITOR - Processando comentários...")
        print("="*60)
        
        # Obtém comentários (simulado)
        new_comments = self.simulator.get_new_comments()
        
        results = []
        for comment in new_comments[:CONFIG["max_comments_per_run"]]:
            result = self.analyzer.analyze_comment(comment)
            results.append(result)
            
            # Atualiza estatísticas
            self.stats["total_processed"] += 1
            sentiment = result["sentiment"]["sentiment"]
            self.stats["by_sentiment"][sentiment] = self.stats["by_sentiment"].get(sentiment, 0) + 1
            
            if result["priority"] == "high":
                self.stats["high_priority"] += 1
            
            if result["suggested_response"]:
                self.stats["total_replied"] += 1
        
        # Salva histórico
        self.comments_history.extend(results)
        self._save_log()
        
        return results
    
    def display_results(self, results: list):
        """Mostra resultados do processamento"""
        
        print(f"\n📊 Processados: {len(results)} comentários\n")
        
        for i, result in enumerate(results, 1):
            emoji = {
                "positive": "✅",
                "negative": "⚠️",
                "question": "❓",
                "help": "🆘"
            }.get(result["sentiment"]["sentiment"], "💬")
            
            print(f"{i}. {emoji} @{result['author']}")
            print(f"   📝 {result['text']}")
            print(f"   🎯 Sentimento: {result['sentiment']['sentiment']}")
            
            if result["suggested_response"]:
                print(f"   💬 Resposta sugerida: {result['suggested_response']}")
            
            if result["keywords"]:
                print(f"   ⚠️  Keywords: {', '.join(result['keywords'])}")
            
            print()
    
    def display_stats(self):
        """Mostra estatísticas do monitor"""
        
        print("\n📈 ESTATÍSTICAS DO MONITOR:")
        print("-" * 40)
        print(f"   Total processados: {self.stats['total_processed']}")
        print(f"   Com resposta: {self.stats['total_replied']}")
        print(f"   Alta prioridade: {self.stats['high_priority']}")
        print(f"   Por sentimento:")
        for sentiment, count in self.stats["by_sentiment"].items():
            print(f"      - {sentiment}: {count}")
    
    def _save_log(self):
        """Salva log de comentários"""
        
        log_data = {
            "generated_at": datetime.now().isoformat(),
            "stats": self.stats,
            "comments": self.comments_history[-100:]  # Últimos 100
        }
        
        with open(self.log_file, 'w') as f:
            json.dump(log_data, f, indent=2, ensure_ascii=False)
    
    def run(self, iterations: int = 1):
        """Executa o monitor"""
        
        print("\n" + "="*60)
        print("🤖 YOUTUBE COMMENT MONITOR BOT")
        print("="*60)
        print(f"   Channel: {CONFIG['channel_id']}")
        print(f"   Intervalo: {CONFIG['check_interval']}s")
        print(f"   Auto-reply: {'Ativado' if CONFIG['auto_reply'] else 'Desativado'}")
        print("="*60)
        
        for i in range(iterations):
            print(f"\n🔄 Iteração {i+1}/{iterations}")
            
            # Processa comentários
            results = self.process_comments()
            
            # Mostra resultados
            self.display_results(results)
            
            # Mostra estatísticas
            self.display_stats()
            
            if i < iterations - 1:
                print(f"\n⏰ Próxima verificação em {CONFIG['check_interval']} segundos...")
                time.sleep(CONFIG['check_interval'])
        
        print("\n" + "="*60)
        print("✅ MONITORAMENTO CONCLUÍDO!")
        print("="*60)
        
        # Salva relatório final
        self._save_log()
        print(f"\n📁 Log salvo em: {self.log_file}")

# ================================================================
# EXECUÇÃO
# ================================================================

if __name__ == "__main__":
    monitor = CommentMonitor()
    monitor.run(iterations=1)
