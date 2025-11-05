#============================================
#HTML Report Module for Titanic Analysis
#Author: Yulius (Data Analytics)
#============================================

from datetime import datetime
import webbrowser
import os
import base64

def generate_html_report(df_clean, output_file="output/titanic/titanic_report.html"):
    """
    Generate HTML report from cleaned Titanic dataset
    
    Parameters:
    df_clean (DataFrame): Cleaned Titanic dataset
    output_file (str): Output HTML file path
    
    Returns:
    str: Path to generated HTML file
    """
    
    # Calculate insights
    overall_survival = df_clean['Survived'].mean() * 100
    gender_survival = df_clean.groupby('Sex')['Survived'].mean() * 100
    class_survival = df_clean.groupby('Pclass')['Survived'].mean() * 100
    
    # Age group analysis
    children = df_clean[df_clean['Age'] < 15]
    adults = df_clean[(df_clean['Age'] >= 15) & (df_clean['Age'] < 60)]
    elderly = df_clean[df_clean['Age'] >= 60]
    
    insights = {
        'total_passengers': len(df_clean),
        'total_survived': df_clean['Survived'].sum(),
        'overall_survival': overall_survival,
        'female_survival': gender_survival['female'],
        'male_survival': gender_survival['male'],
        'class1_survival': class_survival[1],
        'class2_survival': class_survival[2] if 2 in class_survival else 0,
        'class3_survival': class_survival[3] if 3 in class_survival else 0,
        'children_survival': children['Survived'].mean() * 100 if len(children) > 0 else 0,
        'adults_survival': adults['Survived'].mean() * 100 if len(adults) > 0 else 0,
        'elderly_survival': elderly['Survived'].mean() * 100 if len(elderly) > 0 else 0,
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
        'gender': image_to_base64("output/titanic/gender_survival.png"),
        'class': image_to_base64("output/titanic/class_survival.png"),
        'age': image_to_base64("output/titanic/age_distribution.png"),
        'fare': image_to_base64("output/titanic/fare_boxplot.png"),
        'correlation': image_to_base64("output/titanic/correlation_heatmap.png")
    }
    
    # Generate HTML content
    html_content = f"""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📊 Laporan Analisis Titanic</title>
</script>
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
            <h1><i class="fas fa-ship"></i> Analisis Titanic</h1>
            <p class="lead">Laporan Komprehensif Faktor Keselamatan Penumpang</p>
            <p><i class="fas fa-user"></i> Yulius (Data Analytics) | <i class="fas fa-calendar"></i> {datetime.now().strftime('%d %B %Y')}</p>
        </div>

        <div class="content">
            <!-- Key Metrics -->
            <div class="row">
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['total_passengers']}</div>
                        <div class="metric-label"><i class="fas fa-users"></i> Total Penumpang</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['total_survived']}</div>
                        <div class="metric-label"><i class="fas fa-heart"></i> Jumlah Selamat</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['overall_survival']:.1f}%</div>
                        <div class="metric-label"><i class="fas fa-percentage"></i> Tingkat Keselamatan</div>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="metric-card">
                        <div class="metric-value">{insights['female_survival']:.1f}%</div>
                        <div class="metric-label"><i class="fas fa-female"></i> Keselamatan Wanita</div>
                    </div>
                </div>
            </div>

            <!-- Charts -->
            <div class="row">
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5><i class="fas fa-chart-bar"></i> Survival Rate by Gender</h5>
                        <img src="{charts['gender']}" alt="Gender Survival Chart" class="chart-image">
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5><i class="fas fa-chart-bar"></i> Survival Rate by Passenger Class</h5>
                        <img src="{charts['class']}" alt="Class Survival Chart" class="chart-image">
                    </div>
                </div>
            </div>

            <div class="row">
                <div class="col-md-6">
                    <div class="chart-container">
                        <h5><i class="fas fa-chart-area"></i> Distribusi Umur Penumpang</h5>
                        <img src="{charts['age']}" alt="Age Distribution Chart" class="chart-image">
                    </div>
                </div>
                <div class="col-md-6">
                    <!-- <div class="chart-container">
                        <h5><i class="fas fa-chart-line"></i> Distribusi Harga Tiket</h5>
                        <img src="{charts['fare']}" alt="Fare Distribution Chart" class="chart-image">
                    </div> -->
                </div>
            </div>

            <!-- <div class="row">
                <div class="col-md-12">
                    <div class="chart-container">
                        <h5><i class="fas fa-th"></i> Heatmap Korelasi Variabel Numerik</h5>
                        <img src="{charts['correlation']}" alt="Correlation Heatmap" class="chart-image">
                    </div>
                </div>
            </div> -->

            <!-- Insights Section -->
            <div class="insight-section">
                <h2 class="section-title"><i class="fas fa-lightbulb"></i> Insight Utama</h2>
                
                <div class="insight-item">
                    <h4><i class="fas fa-venus-mars"></i> 1. Disparitas Gender yang Ekstrem</h4>
                    <p>Wanita memiliki tingkat keselamatan <span class="highlight">{insights['female_survival']:.1f}%</span> 
                    dibandingkan pria hanya <span class="highlight">{insights['male_survival']:.1f}%</span>. 
                    Hal ini menunjukkan penerapan protokol "women and children first" yang sangat jelas.</p>
                </div>

                <div class="insight-item">
                    <h4><i class="fas fa-crown"></i> 2. Privilege Kelas Sosial</h4>
                    <p>Tingkat keselamatan berkorelasi kuat dengan kelas sosial:</p>
                    <ul>
                        <li>Kelas 1 (First Class): <span class="highlight">{insights['class1_survival']:.1f}%</span></li>
                        <li>Kelas 2 (Second Class): <span class="highlight">{insights['class2_survival']:.1f}%</span></li>
                        <li>Kelas 3 (Third Class): <span class="highlight">{insights['class3_survival']:.1f}%</span></li>
                    </ul>
                </div>

                <div class="insight-item">
                    <h4><i class="fas fa-child"></i> 3. Faktor Usia</h4>
                    <p>Kelompok usia menunjukkan pola keselamatan yang berbeda:</p>
                    <ul>
                        <li>Anak-anak (&lt;15 tahun): <span class="highlight">{insights['children_survival']:.1f}%</span></li>
                        <li>Dewasa (15-59 tahun): <span class="highlight">{insights['adults_survival']:.1f}%</span></li>
                        <li>Lansia (≥60 tahun): <span class="highlight">{insights['elderly_survival']:.1f}%</span></li>
                    </ul>
                </div>
            </div>

            <!-- Recommendations -->
            <div class="recommendation">
                <h4><i class="fas fa-thumbs-up"></i> Rekomendasi Strategis</h4>
                <ul>
                    <li><strong>Protokol Evakuasi:</strong> Standardisasi prosedur yang tidak bias gender atau kelas</li>
                    <li><strong>Akses Fasilitas:</strong> Pemerataan akses sekoci dan jalur evakuasi</li>
                    <li><strong>Pelatihan Khusus:</strong> Fokus pada evakuasi kelompok rentan</li>
                    <li><strong>Monitoring:</strong> Audit berkala sistem keselamatan kapal</li>
                </ul>
            </div>
        </div>

        <div class="footer">
            <p><i class="fas fa-code"></i> Generated with Python, Pandas, Plotly | 
            <i class="fas fa-database"></i> Titanic Dataset | 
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