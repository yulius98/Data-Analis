#============================================
#HTML Report Module for Province Analysis
#Author: Yulius (Data Analytics)
#============================================

from datetime import datetime
import webbrowser
import os
import base64

def generate_html_report(df_clean, output_file="output/province/province_report.html"):
    """
    Generate HTML report from cleaned Province dataset
    
    Parameters:
    df_clean (DataFrame): Cleaned Province dataset
    output_file (str): Output HTML file path
    
    Returns:
    str: Path to generated HTML file
    """
    
    # Calculate insights for province data
    total_provinces = len(df_clean)
    total_population = df_clean['population'].sum()
    avg_population = df_clean['population'].mean()
    total_islands = df_clean['island'].nunique()
    
    # Population analysis by island
    populasi_per_pulau = df_clean.groupby('island')['population'].sum()
    densest_island = populasi_per_pulau.idxmax()
    densest_island_pop = populasi_per_pulau.max()
    
    # Top province by population
    top_province_pop = df_clean.loc[df_clean['population'].idxmax(), 'province_name']
    top_province_pop_value = df_clean['population'].max()
    
    # Top province by population density
    top_province_density = df_clean.loc[df_clean['population_kmsquare'].idxmax(), 'province_name']
    top_province_density_value = df_clean['population_kmsquare'].max()
    
    # Island distribution
    island_count = df_clean['island'].value_counts()
    most_provinces_island = island_count.idxmax()
    most_provinces_count = island_count.max()
    
    insights = {
        'total_provinces': total_provinces,
        'total_population': total_population,
        'avg_population': avg_population,
        'total_islands': total_islands,
        'densest_island': densest_island,
        'densest_island_pop': densest_island_pop,
        'top_province_pop': top_province_pop,
        'top_province_pop_value': top_province_pop_value,
        'top_province_density': top_province_density,
        'top_province_density_value': top_province_density_value,
        'most_provinces_island': most_provinces_island,
        'most_provinces_count': most_provinces_count,
    }
    
    # Function to encode image to base64 for embedding in HTML
    def image_to_base64(image_path):
        """Convert image file to base64 string for HTML embedding"""
        if os.path.exists(image_path):
            with open(image_path, "rb") as img_file:
                encoded_string = base64.b64encode(img_file.read()).decode()
                return f"data:image/png;base64,{encoded_string}"
        else:
            return ""
    
    # Get base64 encoded images from saved matplotlib plots
    charts = {
        'top_pulau_terpadat': image_to_base64("output/province/top_5_pulau_terpadat.png"),
        'distribusi_provinsi': image_to_base64("output/province/distribusi_provinsi_per_pulau.png"),
        'top_provinsi_terpadat': image_to_base64("output/province/top_5_provinsi_terpadat.png"),
        'populasi_per_pulau': image_to_base64("output/province/populasi_per_pulau.png"),
        'correlation': image_to_base64("output/province/correlation_heatmap.png")
    }
    
    # Generate HTML content
    html_content = f"""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📊 Laporan Analisis Provinsi Indonesia</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 20px;
        }}
        .container {{
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
            max-width: 1200px;
            margin: 0 auto;
        }}
        .header {{
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 2rem;
            text-align: center;
        }}
        .content {{ padding: 2rem; }}
        .metric-card {{
            background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
            color: white;
            border-radius: 10px;
            padding: 1.5rem;
            text-align: center;
            margin-bottom: 1rem;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .metric-value {{
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }}
        .metric-label {{
            font-size: 0.9rem;
            opacity: 0.9;
        }}
        .chart-container {{
            background: white;
            border-radius: 10px;
            padding: 1rem;
            margin-bottom: 2rem;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            border: 1px solid #e0e0e0;
            text-align: center;
        }}
        .chart-image {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .insight-section {{
            background: #f8f9fa;
            border-radius: 10px;
            padding: 2rem;
            margin: 2rem 0;
            border-left: 5px solid #3498db;
        }}
        .insight-item {{
            background: white;
            border-radius: 8px;
            padding: 1rem;
            margin: 1rem 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .section-title {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 0.5rem;
            margin-bottom: 1.5rem;
            font-weight: bold;
        }}
        .highlight {{
            background: linear-gradient(135deg, #f39c12 0%, #e67e22 100%);
            color: white;
            padding: 0.3rem 0.6rem;
            border-radius: 5px;
            font-weight: bold;
        }}
        .recommendation {{
            background: linear-gradient(135deg, #27ae60 0%, #2ecc71 100%);
            color: white;
            border-radius: 10px;
            padding: 1.5rem;
            margin: 1rem 0;
        }}
        .footer {{
            background: #2c3e50;
            color: white;
            text-align: center;
            padding: 1rem;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1><i class="fas fa-map-marked-alt"></i> Analisis Provinsi Indonesia</h1>
            <p class="lead">Laporan Komprehensif Demografi dan Populasi</p>
            <p><i class="fas fa-user"></i> Yulius (Data Analytics) | <i class="fas fa-calendar"></i> {datetime.now().strftime('%d %B %Y')}</p>
        </div>

        <div class="content">
            <!-- Key Metrics -->
            <div class="row">
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['total_provinces']}</div>
                        <div class="metric-label"><i class="fas fa-map"></i> Total Provinsi</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['total_population']:,.0f}</div>
                        <div class="metric-label"><i class="fas fa-users"></i> Total Populasi</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['avg_population']:,.0f}</div>
                        <div class="metric-label"><i class="fas fa-chart-line"></i> Rata-rata Populasi</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['total_islands']}</div>
                        <div class="metric-label"><i class="fas fa-island-tropical"></i> Total Pulau</div>
                    </div>
                </div>
            </div>

            <!-- Charts -->
            <div class="row">
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5><i class="fas fa-chart-pie"></i> 5 Pulau dengan Populasi Terpadat</h5>
                        <img src="{charts['top_pulau_terpadat']}" alt="Top 5 Pulau Terpadat Chart" class="chart-image">
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5><i class="fas fa-chart-bar"></i> Distribusi Provinsi per Pulau</h5>
                        <img src="{charts['distribusi_provinsi']}" alt="Distribusi Provinsi Chart" class="chart-image">
                    </div>
                </div>
            </div>

            <div class="row">
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5><i class="fas fa-chart-bar"></i> Top 5 Provinsi Terpadat per KM²</h5>
                        <img src="{charts['top_provinsi_terpadat']}" alt="Top Provinsi Terpadat Chart" class="chart-image">
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5><i class="fas fa-chart-bar"></i> Total Populasi per Pulau</h5>
                        <img src="{charts['populasi_per_pulau']}" alt="Populasi per Pulau Chart" class="chart-image">
                    </div>
                </div>
            </div>

            <div class="row">
                <!--<div class="col-md-12">
                    <div class="chart-container">
                        <h5><i class="fas fa-th"></i> Heatmap Korelasi Variabel Numerik</h5>
                        <img src="{charts['correlation']}" alt="Correlation Heatmap" class="chart-image">
                    </div>
                </div> -->
            </div>

            <!-- Insights Section -->
            <div class="insight-section">
                <h2 class="section-title"><i class="fas fa-lightbulb"></i> Insight Utama</h2>
                
                <div class="insight-item">
                    <h4><i class="fas fa-trophy"></i> 1. Pulau dengan Populasi Terbesar</h4>
                    <p>Pulau <span class="highlight">{insights['densest_island']}</span> merupakan pulau dengan populasi terbesar 
                    mencapai <span class="highlight">{insights['densest_island_pop']:,}</span> jiwa. 
                    Hal ini menunjukkan konsentrasi penduduk yang tinggi di pulau tersebut.</p>
                </div>

                <div class="insight-item">
                    <h4><i class="fas fa-map-marked"></i> 2. Provinsi dengan Populasi Tertinggi</h4>
                    <p>Provinsi dengan populasi tertinggi:</p>
                    <ul>
                        <li>Berdasarkan total populasi: <span class="highlight">{insights['top_province_pop']}</span> 
                            dengan <span class="highlight">{insights['top_province_pop_value']:,}</span> jiwa</li>
                        <li>Berdasarkan kepadatan per km²: <span class="highlight">{insights['top_province_density']}</span> 
                            dengan <span class="highlight">{insights['top_province_density_value']:,.0f}</span> jiwa/km²</li>
                    </ul>
                </div>

                <div class="insight-item">
                    <h4><i class="fas fa-island-tropical"></i> 3. Distribusi Administratif</h4>
                    <p>Dari segi pembagian administratif:</p>
                    <ul>
                        <li>Total provinsi di Indonesia: <span class="highlight">{insights['total_provinces']}</span> provinsi</li>
                        <li>Tersebar di <span class="highlight">{insights['total_islands']}</span> pulau utama</li>
                        <li>Pulau <span class="highlight">{insights['most_provinces_island']}</span> memiliki provinsi terbanyak 
                            dengan <span class="highlight">{insights['most_provinces_count']}</span> provinsi</li>
                    </ul>
                </div>
            </div>

            <!-- Recommendations -->
            <div class="recommendation">
                <h4><i class="fas fa-thumbs-up"></i> Rekomendasi Strategis</h4>
                <ul>
                    <li><strong>Pemerataan Pembangunan:</strong> Fokus pembangunan infrastruktur di pulau dengan populasi rendah</li>
                    <li><strong>Pengelolaan Kepadatan:</strong> Program transmigrasi dari daerah padat ke daerah dengan kepadatan rendah</li>
                    <li><strong>Investasi Regional:</strong> Alokasi anggaran proporsional berdasarkan jumlah populasi dan kepadatan</li>
                    <li><strong>Monitoring Demografi:</strong> Pemantauan berkala pertumbuhan populasi dan dinamika kependudukan</li>
                </ul>
            </div>
        </div>

        <div class="footer">
            <p><i class="fas fa-code"></i> Generated with Python, Pandas, Matplotlib, Seaborn | 
            <i class="fas fa-database"></i> Province Dataset | 
            <i class="fas fa-clock"></i> {datetime.now().strftime('%d %B %Y, %H:%M')}</p>
        </div>
    </div>


</body>
</html>
    """
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Save HTML file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return os.path.abspath(output_file)

def open_report_in_browser(file_path):
    """Open HTML report in default browser"""
    try:
        webbrowser.open(f'file://{file_path}')
        return True
    except:
        return False

if __name__ == "__main__":
    """Test the HTML report generation"""
    import pandas as pd
    
    # Test with sample data
    print("Testing HTML Report Generation...")
    
    try:
        # Load the cleaned province data
        df = pd.read_csv("province_cleaned.csv")
        print(f"✅ Data loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
        
        # Generate HTML report
        report_path = generate_html_report(df)
        print(f"✅ HTML report generated: {report_path}")
        
        # Ask if user wants to open in browser
        open_browser = input("Open report in browser? (y/n): ").lower() == 'y'
        if open_browser:
            if open_report_in_browser(report_path):
                print("✅ Report opened in browser")
            else:
                print("❌ Failed to open report in browser")
        
        print("🎉 Test completed successfully!")
        
    except FileNotFoundError:
        print("❌ Province data file not found. Please run analysis_province.py first.")
    except Exception as e:
        print(f"❌ Error: {e}")