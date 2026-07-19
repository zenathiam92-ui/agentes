#!/usr/bin/env python3
"""
📊 YOUTUBE METRICS DASHBOARD
Dashboard de métricas e análise de performance
"""

import json
from datetime import datetime, timedelta
from pathlib import Path

# ================================================================
# CONFIGURAÇÕES
# ================================================================

CONFIG = {
    "channel_id": "UCEKDqpXJB75rUd7wo_VhZgA",
    "dashboard_refresh": 3600,  # 1 hora
    "metrics_to_track": [
        "views", "likes", "comments", "shares", 
        "watch_time", "subscribers", "ctr", "avg_view_duration"
    ],
    "goals": {
        "min_views_per_video": 1000,
        "min_likes_per_video": 50,
        "min_comments_per_video": 10,
        "target_ctr": 5.0,
        "target_watch_time": 50.0
    }
}

# ================================================================
# SIMULADOR DE MÉTRICAS
# ================================================================

class MetricsSimulator:
    """Simula métricas para demonstração"""
    
    def __init__(self):
        self.videos = [
            {
                "id": "v001",
                "title": "ChatGPT vs Claude vs Gemini - QUAL VENCE?",
                "published_at": "2025-07-15",
                "views": 2450,
                "likes": 180,
                "comments": 45,
                "shares": 23,
                "watch_time": 65.5,
                "ctr": 7.2,
                "avg_view_duration": "4:32",
                "subscribers": 12
            },
            {
                "id": "v002",
                "title": "Como usar IA para produtividade",
                "published_at": "2025-07-10",
                "views": 1850,
                "likes": 145,
                "comments": 38,
                "shares": 18,
                "watch_time": 58.3,
                "ctr": 6.5,
                "avg_view_duration": "4:15",
                "subscribers": 8
            },
            {
                "id": "v003",
                "title": "Tutorial: Criando seu primeiro chatbot",
                "published_at": "2025-07-05",
                "views": 3200,
                "likes": 280,
                "comments": 67,
                "shares": 42,
                "watch_time": 72.1,
                "ctr": 8.1,
                "avg_view_duration": "5:45",
                "subscribers": 25
            },
            {
                "id": "v004",
                "title": "5 dicas para crescer no YouTube",
                "published_at": "2025-06-28",
                "views": 4500,
                "likes": 420,
                "comments": 95,
                "shares": 78,
                "watch_time": 85.2,
                "ctr": 9.5,
                "avg_view_duration": "6:12",
                "subscribers": 45
            },
            {
                "id": "v005",
                "title": "Review: Melhor Notebook para IA em 2025",
                "published_at": "2025-06-20",
                "views": 1200,
                "likes": 65,
                "comments": 22,
                "shares": 8,
                "watch_time": 35.2,
                "ctr": 3.2,
                "avg_view_duration": "3:45",
                "subscribers": 3
            }
        ]
    
    def get_channel_stats(self) -> dict:
        """Retorna estatísticas do canal"""
        
        total_views = sum(v["views"] for v in self.videos)
        total_likes = sum(v["likes"] for v in self.videos)
        total_comments = sum(v["comments"] for v in self.videos)
        total_shares = sum(v["shares"] for v in self.videos)
        total_subs = sum(v["subscribers"] for v in self.videos)
        
        return {
            "channel_id": CONFIG["channel_id"],
            "total_videos": len(self.videos),
            "total_views": total_views,
            "total_likes": total_likes,
            "total_comments": total_comments,
            "total_shares": total_shares,
            "total_subscribers": total_subs,
            "avg_ctr": sum(v["ctr"] for v in self.videos) / len(self.videos),
            "avg_watch_time": sum(v["watch_time"] for v in self.videos) / len(self.videos),
            "engagement_rate": ((total_likes + total_comments + total_shares) / total_views) * 100
        }
    
    def get_videos(self) -> list:
        """Retorna métricas de vídeos"""
        return self.videos

# ================================================================
# ANALISADOR DE PERFORMANCE
# ================================================================

class PerformanceAnalyzer:
    """Analisador de performance do canal"""
    
    def __init__(self):
        self.goals = CONFIG["goals"]
    
    def analyze_video(self, video: dict) -> dict:
        """Analisa performance de um vídeo"""
        
        analysis = {
            "video_id": video["id"],
            "title": video["title"],
            "status": "pending",
            "issues": [],
            "recommendations": [],
            "score": 0
        }
        
        # Verifica views
        if video["views"] < self.goals["min_views_per_video"]:
            analysis["issues"].append(f"Views abaixo da meta ({video['views']} < {self.goals['min_views_per_video']})")
            analysis["recommendations"].append("Melhore o título e thumbnail")
        
        # Verifica likes
        if video["likes"] < self.goals["min_likes_per_video"]:
            analysis["issues"].append(f"Likes abaixo da meta")
        
        # Verifica CTR
        if video["ctr"] < self.goals["target_ctr"]:
            analysis["issues"].append(f"CTR baixo ({video['ctr']}% < {self.goals['target_ctr']}%)")
            analysis["recommendations"].append("Crie thumbnails mais chamativas")
        
        # Verifica watch time
        if video["watch_time"] < self.goals["target_watch_time"]:
            analysis["issues"].append(f"Watch time abaixo da meta")
            analysis["recommendations"].append("Melhore o hook nos primeiros 30 segundos")
        
        # Calcula score
        score = 100
        score -= len(analysis["issues"]) * 15
        analysis["score"] = max(0, score)
        
        # Define status
        if analysis["score"] >= 80:
            analysis["status"] = "excellent"
        elif analysis["score"] >= 60:
            analysis["status"] = "good"
        elif analysis["score"] >= 40:
            analysis["status"] = "needs_improvement"
        else:
            analysis["status"] = "poor"
        
        return analysis
    
    def get_top_performers(self, videos: list, metric: str = "views") -> list:
        """Retorna vídeos com melhor performance"""
        return sorted(videos, key=lambda x: x.get(metric, 0), reverse=True)[:3]
    
    def get_underperformers(self, videos: list) -> list:
        """Retorna vídeos com performance abaixo da média"""
        avg_views = sum(v["views"] for v in videos) / len(videos)
        return [v for v in videos if v["views"] < avg_views * 0.5]

# ================================================================
# DASHBOARD
# ================================================================

class MetricsDashboard:
    """Dashboard de métricas"""
    
    def __init__(self):
        self.simulator = MetricsSimulator()
        self.analyzer = PerformanceAnalyzer()
        self.output_dir = Path("/workspace/project/YouTube")
    
    def generate_report(self) -> dict:
        """Gera relatório completo"""
        
        print("\n" + "="*70)
        print("📊 YOUTUBE METRICS DASHBOARD")
        print("="*70)
        
        # Estatísticas do canal
        channel_stats = self.simulator.get_channel_stats()
        videos = self.simulator.get_videos()
        
        # Header
        print(f"""
📺 CANAL: {CONFIG['channel_id']}
📅 Gerado em: {datetime.now().strftime('%Y-%m-%d %H:%M')}
        """)
        
        # Visão Geral
        print("="*70)
        print("📈 VISÃO GERAL DO CANAL")
        print("="*70)
        print(f"""
┌─────────────────────────────────────────────────────────┐
│  📹 Total de Vídeos:     {channel_stats['total_videos']:>20} │
│  👁️ Total de Views:      {channel_stats['total_views']:>20,} │
│  👍 Total de Likes:       {channel_stats['total_likes']:>20,} │
│  💬 Total de Comentários: {channel_stats['total_comments']:>20,} │
│  🔗 Total de Compartilh.:{channel_stats['total_shares']:>20,} │
│  👥 Novos Inscritos:      {channel_stats['total_subscribers']:>20} │
│  📊 CTR Médio:            {channel_stats['avg_ctr']:>19.1f}% │
│  ⏱️ Watch Time Médio:     {channel_stats['avg_watch_time']:>19.1f}% │
│  💡 Taxa de Engajamento:  {channel_stats['engagement_rate']:>19.1f}% │
└─────────────────────────────────────────────────────────┘
        """)
        
        # Análise de vídeos
        print("="*70)
        print("🎬 ANÁLISE DE VÍDEOS")
        print("="*70)
        
        video_analysis = []
        for video in videos:
            analysis = self.analyzer.analyze_video(video)
            video_analysis.append({**video, **analysis})
            
            status_emoji = {
                "excellent": "🟢",
                "good": "🟡",
                "needs_improvement": "🟠",
                "poor": "🔴"
            }.get(analysis["status"], "⚪")
            
            print(f"""
{status_emoji} {video['title'][:50]}
   Score: {analysis['score']}/100 | Views: {video['views']:,} | CTR: {video['ctr']}%
            """)
            
            if analysis["issues"]:
                print("   ⚠️  Problemas:")
                for issue in analysis["issues"]:
                    print(f"      - {issue}")
            
            if analysis["recommendations"]:
                print("   💡 Recomendações:")
                for rec in analysis["recommendations"][:3]:
                    print(f"      - {rec}")
        
        # Top Performers
        print("="*70)
        print("🏆 TOP 3 VÍDEOS")
        print("="*70)
        top_videos = self.analyzer.get_top_performers(videos, "views")
        for i, video in enumerate(top_videos, 1):
            print(f"   {i}. {video['title'][:45]}")
            print(f"      Views: {video['views']:,} | Likes: {video['likes']} | CTR: {video['ctr']}%")
        
        # Recomendações gerais
        print("="*70)
        print("🎯 RECOMENDAÇÕES GERAIS")
        print("="*70)
        
        recommendations = [
            "📅 Publique conteúdo de forma consistente (2-3x por semana)",
            "🎨 Melhore thumbnails com cores vibrantes e rostos",
            "⏱️ Hook nos primeiros 5 segundos para reter espectadores",
            "💬 Responda comentários para aumentar engajamento",
            "🔍 Use SEO adequado: título, descrição, tags",
            "📱 Crie Shorts para atrair novos inscritos",
            "📊 Analise métricas semanalmente e ajuste estratégia",
            "🎵 Use músicas e sons trending nos Shorts",
        ]
        
        for rec in recommendations:
            print(f"   {rec}")
        
        # Salva relatório
        report = {
            "generated_at": datetime.now().isoformat(),
            "channel_stats": channel_stats,
            "videos_analysis": video_analysis,
            "top_performers": top_videos,
            "recommendations": recommendations
        }
        
        report_file = self.output_dir / "metrics_report.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"\n✅ Relatório salvo em: {report_file}")
        
        return report

# ================================================================
# CALENDÁRIO EDITORIAL
# ================================================================

class EditorialCalendar:
    """Calendário editorial para YouTube"""
    
    def __init__(self):
        self.calendar = []
        self.content_ideas = {
            "monday": ["Motivational", "Tips"],
            "tuesday": ["Tutorial", "How-to"],
            "wednesday": ["Comparison", "Review"],
            "thursday": ["News", "Trends"],
            "friday": ["Compilation", "Top 5"],
            "saturday": ["Shorts Day", "Community"],
            "sunday": ["Live", "Q&A"]
        }
    
    def generate_calendar(self, weeks: int = 4) -> list:
        """Gera calendário editorial"""
        
        print("\n" + "="*70)
        print("📅 CALENDÁRIO EDITORIAL")
        print("="*70)
        
        start_date = datetime.now()
        
        for week in range(weeks):
            print(f"\n📆 SEMANA {week + 1}")
            print("-" * 50)
            
            for day_offset in range(7):
                date = start_date + timedelta(weeks=week, days=day_offset)
                day_name = date.strftime("%A")
                date_str = date.strftime("%d/%m/%Y")
                
                # Escolhe tipo de conteúdo baseado no dia
                content_type = self.content_ideas.get(day_name.lower(), ["Content"])[0]
                
                # Gera ideia de conteúdo
                content_idea = self._generate_content_idea(day_name, week)
                
                print(f"   📅 {day_name[:3]} - {date_str}: {content_type}")
                print(f"      💡 {content_idea}")
                print()
        
        return self.calendar
    
    def _generate_content_idea(self, day: str, week: int) -> str:
        """Gera ideia de conteúdo baseada no dia"""
        
        ideas = {
            "Monday": [
                "5 formas de usar IA na sua rotina",
                "Como começar com ChatGPT em 2025",
                "Dicas de produtividade com ferramentas de IA"
            ],
            "Tuesday": [
                "Tutorial completo de Claude para devs",
                "Como criar prompts eficientes",
                " passo a passo: Automação com IA"
            ],
            "Wednesday": [
                "ChatGPT vs Claude: Qual escolher?",
                "Gemini vs Copilot: Comparação completa",
                "Melhor IA para cada finalidade"
            ],
            "Thursday": [
                "Novidades do mundo da IA",
                "Tendências em inteligência artificial",
                "O que mudou na IA esta semana"
            ],
            "Friday": [
                "Top 5 ferramentas de IA",
                "Melhores prompts para productivity",
                "Compilation dos melhores hacks de IA"
            ],
            "Saturday": [
                "Short: Dica rápida de IA",
                "Short: Truque que poucos conhecem",
                "Short: Antes e depois"
            ],
            "Sunday": [
                "Perguntas da comunidade respondidas",
                "Q&A ao vivo: Tire suas dúvidas",
                "Resumo da semana em IA"
            ]
        }
        
        content_list = ideas.get(day, ["Conteúdo especial"])
        return content_list[week % len(content_list)]

# ================================================================
# EXECUÇÃO
# ================================================================

def main():
    """Função principal"""
    
    print("\n" + "="*70)
    print("📊 YOUTUBE AUTOMATION SUITE - COMPLETE PACKAGE")
    print("="*70)
    
    # Dashboard de Métricas
    print("\n[1/2] Gerando Dashboard de Métricas...")
    dashboard = MetricsDashboard()
    dashboard.generate_report()
    
    # Calendário Editorial
    print("\n[2/2] Gerando Calendário Editorial...")
    calendar = EditorialCalendar()
    calendar.generate_calendar(weeks=4)
    
    print("\n" + "="*70)
    print("✅ DASHBOARD E CALENDÁRIO GERADOS!")
    print("="*70)
    print(f"""
📁 Arquivos criados:
   - metrics_report.json    (Relatório de métricas)
   - content_plan.json      (Plano de conteúdo)
   - schedule.json          (Agendamento)
   - comment_log.json       (Log de comentários)

📍 Localização: /workspace/project/YouTube/

🚀 Próximos passos:
   1. Analise o relatório de métricas
   2. Siga o calendário editorial
   3. Monitore comentários diariamente
   4. Acompanhe KPIs semanalmente
    """)

if __name__ == "__main__":
    main()
