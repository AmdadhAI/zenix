import re

md_path = "/Users/amdad/.gemini/antigravity/brain/ed32cd46-fe03-4a50-acb2-9bb33713d401/zenix_monthly_calendar.md"
html_out_path = "/Volumes/portable/Antigravity/Zenixmarketing/index.html"

with open(md_path, 'r', encoding='utf-8') as f:
    content = f.read()

header_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Zenix Marketing: Monthly Content Calendar (Month 1)</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        :root {
            --primary: #6366f1;
            --primary-dark: #4f46e5;
            --text-main: #1f2937;
            --text-muted: #4b5563;
            --bg-page: #f9fafb;
            --bg-card: #ffffff;
            --border: #e5e7eb;
            --shadow: 0 1px 3px rgba(0,0,0,0.1);
        }

        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-page);
            color: var(--text-main);
            line-height: 1.5;
            margin: 0;
            padding: 40px 20px;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
        }

        header {
            text-align: center;
            margin-bottom: 50px;
            padding-bottom: 30px;
            border-bottom: 2px solid var(--border);
        }

        .logo {
            font-size: 24px;
            font-weight: 700;
            color: var(--primary);
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 10px;
        }

        h1 {
            font-size: 32px;
            font-weight: 800;
            margin: 0 0 10px 0;
            color: #111827;
        }

        .subtitle {
            font-size: 16px;
            color: var(--text-muted);
            margin: 0;
        }

        .week-section {
            margin-bottom: 60px;
        }

        .week-title {
            font-size: 24px;
            font-weight: 800;
            color: #111827;
            margin-bottom: 25px;
            padding-bottom: 8px;
            border-bottom: 2px solid var(--primary);
        }

        .post-card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: var(--shadow);
            page-break-inside: avoid;
        }

        .post-meta {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 12px;
            border-bottom: 1px solid var(--border);
        }

        .post-number {
            font-size: 14px;
            font-weight: 700;
            color: var(--primary);
            text-transform: uppercase;
        }

        .post-type {
            font-size: 12px;
            font-weight: 600;
            background: #e0e7ff;
            color: var(--primary-dark);
            padding: 4px 10px;
            border-radius: 9999px;
            text-transform: uppercase;
        }

        .post-concept {
            font-size: 20px;
            font-weight: 700;
            color: #111827;
            margin: 0 0 15px 0;
        }

        .slide-list {
            list-style: none;
            padding: 0;
            margin: 0;
        }

        .slide-item {
            background: #f9fafb;
            border: 1px dashed var(--border);
            border-radius: 8px;
            padding: 12px 18px;
            margin-bottom: 10px;
            font-size: 14px;
        }

        .slide-label {
            font-weight: 700;
            color: var(--primary-dark);
            display: block;
            margin-bottom: 4px;
        }

        .caption-box {
            background: #f5f3ff;
            border-left: 4px solid #8b5cf6;
            padding: 16px 20px;
            border-radius: 0 8px 8px 0;
            font-size: 14px;
            white-space: pre-wrap;
        }

        .script-box {
            background: #fffbeb;
            border-left: 4px solid #f59e0b;
            padding: 16px 20px;
            border-radius: 0 8px 8px 0;
            font-size: 14px;
        }

        .script-segment {
            margin-bottom: 10px;
        }

        .script-segment span {
            font-weight: 700;
            color: #b45309;
        }
    </style>
</head>
<body>

<div class="container">
    <header>
        <div class="logo">Zenix Marketing</div>
        <h1>Month 1 Content Calendar</h1>
        <p class="subtitle">High-Converting Copy Edition (28 Posts)</p>
    </header>
"""

html_output = header_template

weeks = re.split(r'## Week \d+:', content)
# Skip the first part (intro)
for i in range(1, len(weeks)):
    week_lines = weeks[i].strip().split('\n')
    week_title = f"Week {i}: {week_lines[0].strip()}"
    
    html_output += f'    <!-- WEEK {i} -->\n'
    html_output += f'    <div class="week-section">\n'
    html_output += f'        <div class="week-title">{week_title}</div>\n\n'
    
    posts_str = weeks[i].split('### Post')
    for j in range(1, len(posts_str)):
        post_chunk = posts_str[j].strip()
        lines = post_chunk.split('\n')
        
        header_line = lines[0].strip()
        post_num = header_line.split(':')[0].strip()
        post_type = header_line.split(':', 1)[1].strip() if ':' in header_line else header_line
        
        concept = ""
        for line in lines:
            if line.startswith('**Concept:**'):
                concept = line.replace('**Concept:**', '').strip().strip('"')
                break
                
        html_output += f'        <div class="post-card">\n'
        html_output += f'            <div class="post-meta">\n'
        html_output += f'                <span class="post-number">Week {i} &middot; Post {post_num}</span>\n'
        html_output += f'                <span class="post-type">{post_type}</span>\n'
        html_output += f'            </div>\n'
        html_output += f'            <h3 class="post-concept">{concept}</h3>\n'
        
        if 'Carousel' in post_type:
            html_output += '            <ul class="slide-list">\n'
            for line in lines:
                if line.startswith('*   **Slide'):
                    match = re.match(r'\*\s+\*\*(Slide.*?)\*\*(.*)', line)
                    if match:
                        slide_label = match.group(1).strip()
                        slide_text = match.group(2).strip().replace(':', '', 1).strip()
                        # convert strong markdown to html
                        slide_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', slide_text)
                        slide_text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', slide_text)
                        html_output += f'                <li class="slide-item"><span class="slide-label">{slide_label}</span>{slide_text}</li>\n'
            html_output += '            </ul>\n'
            
        elif 'Graphic' in post_type:
            graphic_text = ""
            caption = ""
            for line in lines:
                if line.startswith('*   **Graphic Text'):
                    graphic_text = line.split('**:', 1)[1].strip() if '**:' in line else line.split(')', 1)[1].strip()
                elif line.startswith('*   **Caption:**'):
                    caption = line.replace('*   **Caption:**', '').strip()
            
            html_output += '            <div style="font-weight: 700; margin-bottom: 8px;">Graphic Image Text:</div>\n'
            html_output += f'            <p style="background: #f3f4f6; padding: 12px; border-radius: 6px; font-size: 14px; margin-bottom: 15px;">"{graphic_text}"</p>\n'
            html_output += '            <div style="font-weight: 700; margin-bottom: 8px;">Caption:</div>\n'
            html_output += f'            <div class="caption-box">{caption}</div>\n'
            
        elif 'Reel' in post_type or 'Short' in post_type:
            html_output += '            <div class="script-box">\n'
            for line in lines:
                if line.startswith('*   **'):
                    match = re.match(r'\*\s+\*\*(.*?)\*\*(.*)', line)
                    if match:
                        label = match.group(1).strip()
                        text = match.group(2).strip().replace(':', '', 1).strip()
                        html_output += f'                <div class="script-segment"><span>{label}</span> {text}</div>\n'
            html_output += '            </div>\n'
            
        html_output += f'        </div>\n\n'
        
    html_output += f'    </div>\n\n'

html_output += """</div>
</body>
</html>
"""

with open(html_out_path, 'w', encoding='utf-8') as f:
    f.write(html_output)

with open("/Volumes/portable/Antigravity/Zenixmarketing/zenix_monthly_calendar.html", 'w', encoding='utf-8') as f:
    f.write(html_output)

print("HTML generated successfully.")
