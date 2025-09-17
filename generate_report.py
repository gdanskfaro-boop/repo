
def generate_professional_html_report(filename, summary_df, error, reporting_date):
    style = """
    <style>
    html { box-sizing: border-box; }
    *, *:before, *:after { box-sizing: inherit; }
    body {
        font-family: 'Segoe UI', 'Roboto', Arial, sans-serif;
        background: #faf9f7;
        color: #333;
        margin: 0; padding: 0;
    }
    .container {
        max-width: 900px;
        margin: 32px auto;
        background: #fff;
        border-radius: 18px;
        box-shadow: 0 4px 24px rgba(255,140,0,0.08), 0 1.5px 6px rgba(0,0,0,0.04);
        padding: 36px 32px 32px 32px;
    }
    h1, h2, h3 {
        color: #ff7900;
        margin-top: 0.5em;
        margin-bottom: 0.5em;
        font-weight: 700;
    }
    .section {
        margin-bottom: 32px;
        padding: 24px 20px;
        border-radius: 12px;
        background: #fff7f0;
        border: 1.5px solid #ffe0b2;
        box-shadow: 0 2px 8px rgba(255,140,0,0.04);
    }
    .section-title {
        color: #ff7900;
        font-size: 1.25em;
        margin-bottom: 0.5em;
        font-weight: 600;
    }
    .info {
        color: #ff7900;
        font-weight: 600;
    }
    table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        margin-top: 12px;
        background: #fff;
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 1px 4px rgba(255,140,0,0.05);
    }
    th, td {
        padding: 12px 10px;
        text-align: left;
    }
    th {
        background: linear-gradient(90deg, #ffb347 0%, #ff7900 100%);
        color: #fff;
        font-weight: 700;
        border-bottom: 2px solid #ff7900;
    }
    tr:nth-child(even) td {
        background: #fff3e0;
    }
    tr:hover td {
        background: #ffe0b2;
    }
    .highlight {
        color: #ff7900;
        font-weight: bold;
    }
    ul {
        list-style: none;
        padding-left: 0;
    }
    ul li::before {
        content: "●";
        color: #ff7900;
        font-size: 1.1em;
        margin-right: 0.7em;
        vertical-align: middle;
    }
    @media (max-width: 700px) {
        .container { padding: 10px 2vw; }
        table, thead, tbody, th, td, tr { font-size: 0.98em; }
    }
    </style>
    """
    html = f"""<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Raport analizy: {filename}</title>
    {style}
</head>
<body>
<div class="container">
    <h1>Raport analizy pliku Excel</h1>
    <div class="section">
        <div class="section-title">Informacje o pliku</div>
        <ul>
            <li><span class="info">Nazwa pliku:</span> <span class="highlight">{filename}</span></li>
            <li><span class="info">Data raportowania:</span> <span class="highlight">{reporting_date}</span></li>
            <li><span class="info">Data wygenerowania raportu:</span> <span class="highlight">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span></li>
        </ul>
    </div>
    <div class="section">
        <div class="section-title">Podsumowanie analizy</div>
        {"<h2 style='color:#ff7900'>" + error + "</h2>" if error else ""}
        {summary_df_to_html(summary_df) if summary_df is not None else ""}
    </div>
</div>
</body>
</html>
"""
    return html