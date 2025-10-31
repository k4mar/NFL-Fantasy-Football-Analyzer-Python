"""
NFL Fantasy Football Player Analyzer
Analyzes player statistics and predicts fantasy points using data science
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import json

class FantasyFootballAnalyzer:
    def __init__(self):
        """Initialize the Fantasy Football Analyzer"""
        self.players = []
        self.scoring_system = {
            'passing_yards': 0.04,
            'passing_td': 4,
            'interception': -2,
            'rushing_yards': 0.1,
            'rushing_td': 6,
            'reception': 1,  # PPR scoring
            'receiving_yards': 0.1,
            'receiving_td': 6,
            'fumble': -2
        }
    
    def add_player(self, name, position, stats):
        """Add a player with their statistics"""
        player = {
            'name': name,
            'position': position,
            'stats': stats,
            'fantasy_points': self.calculate_fantasy_points(stats)
        }
        self.players.append(player)
        return player
    
    def calculate_fantasy_points(self, stats):
        """Calculate fantasy points based on player statistics"""
        points = 0
        for stat, value in stats.items():
            if stat in self.scoring_system:
                points += value * self.scoring_system[stat]
        return round(points, 2)
    
    def predict_next_week(self, player_name):
        """Predict next week's fantasy points using moving average"""
        player = self.get_player(player_name)
        if not player:
            return None
        
        # Simulate historical data with some variance
        historical_points = [player['fantasy_points']]
        for _ in range(4):
            variance = np.random.uniform(-3, 5)
            historical_points.append(player['fantasy_points'] + variance)
        
        # Calculate weighted moving average (recent games weighted more)
        weights = np.array([0.1, 0.15, 0.2, 0.25, 0.3])
        predicted = np.average(historical_points, weights=weights)
        
        return round(predicted, 2)
    
    def get_player(self, name):
        """Retrieve player by name"""
        for player in self.players:
            if player['name'].lower() == name.lower():
                return player
        return None
    
    def get_top_players(self, position=None, limit=10):
        """Get top fantasy players by position"""
        filtered = self.players
        if position:
            filtered = [p for p in self.players if p['position'] == position]
        
        sorted_players = sorted(filtered, key=lambda x: x['fantasy_points'], reverse=True)
        return sorted_players[:limit]
    
    def compare_players(self, player1_name, player2_name):
        """Compare two players side by side"""
        p1 = self.get_player(player1_name)
        p2 = self.get_player(player2_name)
        
        if not p1 or not p2:
            return "One or both players not found"
        
        comparison = {
            'player1': {'name': p1['name'], 'points': p1['fantasy_points']},
            'player2': {'name': p2['name'], 'points': p2['fantasy_points']},
            'difference': abs(p1['fantasy_points'] - p2['fantasy_points']),
            'better_player': p1['name'] if p1['fantasy_points'] > p2['fantasy_points'] else p2['name']
        }
        return comparison
    
    def generate_draft_strategy(self):
        """Generate draft strategy based on positional scarcity"""
        positions = {}
        for player in self.players:
            pos = player['position']
            if pos not in positions:
                positions[pos] = []
            positions[pos].append(player['fantasy_points'])
        
        strategy = {}
        for pos, points in positions.items():
            avg_points = np.mean(points)
            std_dev = np.std(points)
            strategy[pos] = {
                'average_points': round(avg_points, 2),
                'volatility': round(std_dev, 2),
                'priority': 'HIGH' if std_dev > 5 else 'MEDIUM' if std_dev > 3 else 'LOW'
            }
        
        return strategy
    
    def visualize_top_performers(self, position=None):
        """Create visualization of top performers"""
        top_players = self.get_top_players(position, limit=10)
        
        names = [p['name'] for p in top_players]
        points = [p['fantasy_points'] for p in top_players]
        
        plt.figure(figsize=(12, 6))
        bars = plt.bar(names, points, color='#1f77b4', edgecolor='black', linewidth=1.2)
        
        # Color the top 3 differently
        if len(bars) >= 3:
            bars[0].set_color('#FFD700')  # Gold
            bars[1].set_color('#C0C0C0')  # Silver
            bars[2].set_color('#CD7F32')  # Bronze
        
        plt.xlabel('Player Name', fontsize=12, fontweight='bold')
        plt.ylabel('Fantasy Points', fontsize=12, fontweight='bold')
        title = f"Top 10 {position if position else 'All'} Players - Fantasy Points"
        plt.title(title, fontsize=14, fontweight='bold')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.grid(axis='y', alpha=0.3)
        
        return plt
    
    def export_to_json(self, filename='fantasy_data.json'):
        """Export player data to JSON"""
        with open(filename, 'w') as f:
            json.dump(self.players, f, indent=4)
        return f"Data exported to {filename}"
    
    def calculate_team_score(self, player_names):
        """Calculate total fantasy score for a team"""
        total = 0
        team_players = []
        for name in player_names:
            player = self.get_player(name)
            if player:
                total += player['fantasy_points']
                team_players.append(player)
        
        return {
            'total_points': round(total, 2),
            'players': team_players,
            'average_per_player': round(total / len(player_names), 2) if player_names else 0
        }


def demo():
    """Demonstration of the Fantasy Football Analyzer"""
    analyzer = FantasyFootballAnalyzer()
    
    # Add sample players
    analyzer.add_player("Patrick Mahomes", "QB", {
        'passing_yards': 312,
        'passing_td': 3,
        'interception': 1,
        'rushing_yards': 22
    })
    
    analyzer.add_player("Josh Allen", "QB", {
        'passing_yards': 285,
        'passing_td': 2,
        'interception': 0,
        'rushing_yards': 45,
        'rushing_td': 1
    })
    
    analyzer.add_player("Christian McCaffrey", "RB", {
        'rushing_yards': 115,
        'rushing_td': 2,
        'reception': 8,
        'receiving_yards': 67,
        'receiving_td': 1
    })
    
    analyzer.add_player("Tyreek Hill", "WR", {
        'reception': 9,
        'receiving_yards': 143,
        'receiving_td': 2
    })
    
    analyzer.add_player("Stefon Diggs", "WR", {
        'reception': 7,
        'receiving_yards': 102,
        'receiving_td': 1
    })
    
    analyzer.add_player("Travis Kelce", "TE", {
        'reception': 6,
        'receiving_yards': 81,
        'receiving_td': 1
    })
    
    print("=" * 60)
    print("NFL FANTASY FOOTBALL ANALYZER")
    print("=" * 60)
    
    # Display top QBs
    print("\n📊 TOP QUARTERBACKS:")
    for i, player in enumerate(analyzer.get_top_players('QB', 5), 1):
        print(f"{i}. {player['name']}: {player['fantasy_points']} pts")
    
    # Compare two players
    print("\n⚔️  PLAYER COMPARISON:")
    comparison = analyzer.compare_players("Patrick Mahomes", "Josh Allen")
    print(f"{comparison['player1']['name']}: {comparison['player1']['points']} pts")
    print(f"{comparison['player2']['name']}: {comparison['player2']['points']} pts")
    print(f"Winner: {comparison['better_player']} (by {comparison['difference']} pts)")
    
    # Prediction
    print("\n🔮 NEXT WEEK PREDICTION:")
    prediction = analyzer.predict_next_week("Christian McCaffrey")
    print(f"Christian McCaffrey projected: {prediction} pts")
    
    # Draft strategy
    print("\n📋 DRAFT STRATEGY:")
    strategy = analyzer.generate_draft_strategy()
    for position, data in strategy.items():
        print(f"{position}: Avg {data['average_points']} pts | Priority: {data['priority']}")
    
    # Team calculation
    print("\n🏈 MY FANTASY TEAM:")
    team = analyzer.calculate_team_score([
        "Josh Allen", "Christian McCaffrey", "Tyreek Hill", "Travis Kelce"
    ])
    print(f"Total Team Points: {team['total_points']}")
    print(f"Average Per Player: {team['average_per_player']}")
    
    # Export data
    print("\n💾 EXPORTING DATA...")
    print(analyzer.export_to_json())
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demo()
