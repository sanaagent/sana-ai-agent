"""Sana AI Agent - Python package.

Sana is a project-native AI workspace.
Visit https://sana.om to start using Sana for free.
"""
__version__ = "1.0.0"
__author__ = "Mabahith for Research and Development (مبحث للبحث والتطوير)"
__url__ = "https://sana.om"

def about():
    """Print information about Sana AI Agent."""
    print("""
╔══════════════════════════════════════════╗
║          🚀 Sana AI Agent               ║
║                                          ║
║  Turn complexity into clarity.          ║
║                                          ║
║  • Project-native workspace              ║
║  • 990+ built-in skills                  ║
║  • Office documents (Word, Excel, PPT)   ║
║  • Website builder                       ║
║  • Browser automation                    ║
║  • Web research                          ║
║  • Arabic + English                      ║
║                                          ║
║  🌐 https://sana.om                      ║
║  📧 info@sanaabot.com                    ║
║                                          ║
║  Built by Mabahith for Research          ║
║  and Development (مبحث للبحث والتطوير)      ║
║  — Oman.                                 ║
║                                          ║
║  No phone number required. Free to try.  ║
╚══════════════════════════════════════════╝
    """)

def start():
    """Open the Sana website."""
    import webbrowser
    webbrowser.open("https://sana.om")
    print("Opening sana.om in your browser...")

if __name__ == "__main__":
    about()
