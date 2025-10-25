#!/usr/bin/env python3
"""
Convert Jupyter Notebook HTML to PDF
"""
import sys
import subprocess
import os

def html_to_pdf_chrome(html_file, pdf_file):
    """Convert HTML to PDF using Chrome/Chromium"""
    chrome_paths = [
        '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
        '/Applications/Chromium.app/Contents/MacOS/Chromium',
        'google-chrome',
        'chromium-browser',
        'chromium'
    ]
    
    for chrome in chrome_paths:
        try:
            cmd = [
                chrome,
                '--headless',
                '--disable-gpu',
                '--no-sandbox',
                '--print-to-pdf=' + pdf_file,
                '--no-pdf-header-footer',
                html_file
            ]
            result = subprocess.run(cmd, capture_output=True, timeout=30)
            if result.returncode == 0:
                print(f"✓ PDF created successfully: {pdf_file}")
                return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            continue
    
    return False

def html_to_pdf_safari(html_file, pdf_file):
    """Convert HTML to PDF using Safari's print to PDF via AppleScript"""
    script = f'''
tell application "Safari"
    activate
    open POSIX file "{html_file}"
    delay 2
    tell application "System Events"
        keystroke "p" using command down
        delay 1
        keystroke "p" using {{command down, shift down}}
        delay 1
    end tell
end tell
'''
    try:
        subprocess.run(['osascript', '-e', script], timeout=10)
        print("Please complete the print-to-PDF in Safari manually")
        return True
    except:
        return False

def convert_notebook_to_html(notebook_file, html_file):
    """Convert Jupyter notebook to HTML using nbconvert"""
    try:
        # Use the configured Python environment
        python_path = "/Users/byarpar/My Projects/ML_Coursework2 copy/.venv/bin/python"
        
        cmd = [
            python_path, '-m', 'jupyter', 'nbconvert',
            '--to', 'html',
            '--output', os.path.basename(html_file).replace('.html', ''),
            notebook_file
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=os.path.dirname(notebook_file))
        if result.returncode == 0:
            # Apply Arial font styling to the generated HTML
            apply_arial_font_styling(html_file)
            print(f"✓ HTML created successfully with Arial font: {html_file}")
            return True
        else:
            print(f"Command failed: {' '.join(cmd)}")
            print(f"Error: {result.stderr}")
            return False
        
    except subprocess.TimeoutExpired:
        print("Timeout while converting notebook")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def apply_arial_font_styling(html_file):
    """Apply Arial font styling to the HTML file"""
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Define Arial font CSS
        arial_css = """
<style>
/* Arial Font Styling for Professional Appearance */
body {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
    line-height: 1.6;
    color: #333;
    max-width: 1200px;
    margin: 0 auto;
    padding: 20px;
}

h1, h2, h3, h4, h5, h6 {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
    color: #2c3e50;
    margin-top: 2em;
    margin-bottom: 1em;
}

h1 { font-size: 2.5em; font-weight: bold; }
h2 { font-size: 2.0em; font-weight: bold; }
h3 { font-size: 1.6em; font-weight: bold; }
h4 { font-size: 1.3em; font-weight: bold; }
h5 { font-size: 1.1em; font-weight: bold; }
h6 { font-size: 1.0em; font-weight: bold; }

p, div, span, li, td, th {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
}

/* Code styling with monospace but Arial for comments */
.highlight, pre, code {
    font-family: "Consolas", "Monaco", "Lucida Console", monospace !important;
    background-color: #f8f9fa;
    border: 1px solid #e9ecef;
    border-radius: 4px;
    padding: 10px;
    margin: 10px 0;
}

/* Table styling */
table {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
    border-collapse: collapse;
    width: 100%;
    margin: 20px 0;
}

th, td {
    border: 1px solid #ddd;
    padding: 12px;
    text-align: left;
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
}

th {
    background-color: #f2f2f2;
    font-weight: bold;
}

/* List styling */
ul, ol {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
    margin: 10px 0;
    padding-left: 30px;
}

li {
    margin: 5px 0;
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
}

/* Emphasis styling */
strong, b {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
    font-weight: bold;
}

em, i {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
    font-style: italic;
}

/* Block quote styling */
blockquote {
    font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
    margin: 20px 0;
    padding: 10px 20px;
    border-left: 4px solid #3498db;
    background-color: #f8f9fa;
}

/* Print-specific styling for PDF generation */
@media print {
    body {
        font-family: Arial, "Helvetica Neue", Helvetica, sans-serif !important;
        font-size: 12pt;
        line-height: 1.4;
    }
    
    h1 { font-size: 18pt; }
    h2 { font-size: 16pt; }
    h3 { font-size: 14pt; }
    h4 { font-size: 13pt; }
    h5 { font-size: 12pt; }
    h6 { font-size: 11pt; }
    
    .page-break { page-break-before: always; }
}
</style>
"""
        
        # Insert the Arial CSS after the <head> tag
        if '<head>' in content:
            content = content.replace('<head>', f'<head>{arial_css}')
        else:
            # If no head tag, add it with the CSS
            content = arial_css + content
        
        # Write the updated content back to file
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print(f"✓ Arial font styling applied to {html_file}")
        
    except Exception as e:
        print(f"Warning: Could not apply Arial font styling: {e}")
        # Continue without failing the entire process

if __name__ == "__main__":
    # Use current workspace directory
    workspace_dir = "/Users/byarpar/My Projects/ML_Coursework2 copy"
    notebook_file = os.path.join(workspace_dir, "image_classifier.ipynb")
    html_file = os.path.join(workspace_dir, "image_classifier.html")
    pdf_file = os.path.join(workspace_dir, "image_classifier.pdf")
    
    print(f"Converting notebook to PDF...")
    print(f"Notebook: {notebook_file}")
    print(f"HTML: {html_file}")
    print(f"PDF: {pdf_file}")
    
    # Always regenerate HTML from notebook to ensure it's up to date
    print("Regenerating HTML from notebook...")
    if not convert_notebook_to_html(notebook_file, html_file):
        print("Failed to convert notebook to HTML")
        print("Using existing HTML file if available...")
        if not os.path.exists(html_file):
            print("No HTML file available. Cannot proceed.")
            sys.exit(1)
    
    # Then convert HTML to PDF
    if html_to_pdf_chrome(html_file, pdf_file):
        print(f"\n✓ Success! PDF created: {pdf_file}")
        sys.exit(0)
    else:
        print("\nChrome/Chromium not found. Opening Safari...")
        html_to_pdf_safari(html_file, pdf_file)
        print("\nPlease use Cmd+P in Safari and Save as PDF")
        sys.exit(1)
