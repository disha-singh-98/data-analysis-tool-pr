#!/usr/bin/env python3
"""
Data Analysis Project - Data Analysis Tool
Author: Disha Singh
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

class DataAnalyzer:
    """Data analysis class for Data Analysis Tool"""
    
    def __init__(self):
        self.data = None
        self.results = {}
        
    def load_sample_data(self):
        """Load sample data for analysis"""
        # Generate sample data
        np.random.seed(42)
        self.data = pd.DataFrame({
            'date': pd.date_range('2025-01-01', periods=100, freq='D'),
            'value': np.random.normal(100, 15, 100),
            'category': np.random.choice(['A', 'B', 'C'], 100),
            'score': np.random.uniform(0, 100, 100)
        })
        print(f"📊 Loaded {len(self.data)} records")
        
    def analyze_data(self):
        """Perform data analysis"""
        if self.data is None:
            self.load_sample_data()
            
        # Basic statistics
        self.results['mean'] = self.data['value'].mean()
        self.results['std'] = self.data['value'].std()
        self.results['count'] = len(self.data)
        
        # Category analysis
        self.results['category_counts'] = self.data['category'].value_counts().to_dict()
        
        print("📈 Analysis Results:")
        print(f"  Mean Value: {self.results['mean']:.2f}")
        print(f"  Standard Deviation: {self.results['std']:.2f}")
        print(f"  Total Records: {self.results['count']}")
        
    def create_visualization(self):
        """Create data visualizations"""
        if self.data is None:
            self.load_sample_data()
            
        plt.figure(figsize=(12, 8))
        
        # Subplot 1: Time series
        plt.subplot(2, 2, 1)
        plt.plot(self.data['date'], self.data['value'])
        plt.title('Value Over Time')
        plt.xticks(rotation=45)
        
        # Subplot 2: Distribution
        plt.subplot(2, 2, 2)
        plt.hist(self.data['value'], bins=20, alpha=0.7)
        plt.title('Value Distribution')
        
        # Subplot 3: Category counts
        plt.subplot(2, 2, 3)
        self.data['category'].value_counts().plot(kind='bar')
        plt.title('Category Distribution')
        
        # Subplot 4: Scatter plot
        plt.subplot(2, 2, 4)
        plt.scatter(self.data['value'], self.data['score'])
        plt.title('Value vs Score')
        
        plt.tight_layout()
        plt.savefig('analysis_results.png', dpi=300, bbox_inches='tight')
        print("📊 Visualization saved as 'analysis_results.png'")

def main():
    """Main function"""
    print("🔬 Starting Data Analysis...")
    
    analyzer = DataAnalyzer()
    analyzer.analyze_data()
    analyzer.create_visualization()
    
    print("✅ Analysis completed successfully!")

if __name__ == "__main__":
    main()
