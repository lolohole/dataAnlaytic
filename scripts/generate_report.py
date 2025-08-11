# scripts/generate_report.py

import os
import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet

# لضمان إمكانية استيراد data_cleaning
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scripts.data_cleaning import load_and_clean

def generate_report():
    # 1. Load and prepare data
    df = load_and_clean()
    df['total_price'] = df['price']
    top_categories = df.groupby('product_category_name_english')['total_price'].sum() \
                       .sort_values(ascending=False).head(10)

    # 2. Prepare output paths
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../output'))
    os.makedirs(output_dir, exist_ok=True)
    chart_path = os.path.join(output_dir, 'top_categories.png')
    pdf_path = os.path.join(output_dir, 'sales_report.pdf')

    # 3. Plot and save chart
    plt.figure(figsize=(10, 5))
    top_categories.plot(kind='bar', color='skyblue')
    plt.title('Top 10 Product Categories by Sales')
    plt.ylabel('Sales (BRL)')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()

    # 4. Create PDF report
    doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("📊 Sales Report", styles['Title']))
    story.append(Spacer(1, 12))
    story.append(Paragraph("This report summarizes the top 10 product categories by total sales value based on the Brazilian eCommerce dataset.", styles['Normal']))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Top 10 Categories by Revenue:", styles['Heading2']))
    story.append(Spacer(1, 12))
    story.append(Image(chart_path, width=450, height=250))
    story.append(Spacer(1, 24))

    # Add textual summary
    for category, value in top_categories.items():
        line = f"{category}: {value:,.2f} BRL"
        story.append(Paragraph(line, styles['Normal']))

    doc.build(story)
    print(f"✅ PDF report generated successfully at:\n{pdf_path}")

if __name__ == "__main__":
    generate_report()
