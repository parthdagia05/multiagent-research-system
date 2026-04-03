"""Entry point for the Multi-Agent Research System."""

import sys
import os

# Fix Windows console encoding for Unicode characters
os.environ["PYTHONIOENCODING"] = "utf-8"
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Configure litellm retry for rate limits BEFORE any imports
os.environ["LITELLM_NUM_RETRIES"] = "10"

# Add project root to path so config/ and src/ are importable
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt
from rich.spinner import Spinner
from rich.live import Live

console = Console()


def print_banner():
    """Display the welcome banner."""
    from config.settings import GROQ_MODEL
    banner = (
        "[bold cyan]Multi-Agent Research System[/bold cyan]\n"
        f"[dim]Powered by CrewAI + Groq ({GROQ_MODEL})[/dim]\n\n"
        "[yellow]3 AI Agents:[/yellow] "
        "Research Analyst -> Business Analyst -> Report Writer\n"
        "[yellow]Output:[/yellow] Professional markdown report saved to output/"
    )
    console.print(Panel(banner, title="[bold white]MARS[/bold white]", border_style="cyan"))


def validate_environment():
    """Check that required environment variables are set."""
    from dotenv import load_dotenv
    load_dotenv()

    from config.settings import GROQ_API_KEY, USE_SERPER

    if not GROQ_API_KEY:
        console.print(
            "[bold red]Error:[/bold red] GROQ_API_KEY not found.\n"
            "1. Copy .env.example to .env\n"
            "2. Add your Groq API key from https://console.groq.com/keys"
        )
        sys.exit(1)

    if USE_SERPER:
        console.print("[green]Search:[/green] Using SerperDev (Google Search)")
    else:
        console.print("[yellow]Search:[/yellow] Using DuckDuckGo (set SERPER_API_KEY for better results)")


def run():
    """Main execution flow."""
    print_banner()
    validate_environment()

    console.print()
    topic = Prompt.ask("[bold cyan]Enter your research topic[/bold cyan]")

    if not topic.strip():
        console.print("[red]No topic provided. Exiting.[/red]")
        sys.exit(1)

    console.print()
    console.print(
        Panel(
            f"[bold]{topic}[/bold]",
            title="[yellow]Researching[/yellow]",
            border_style="yellow",
        )
    )
    console.print()

    try:
        import time
        from src.crew import create_research_crew

        console.print("[bold green]Initializing agents...[/bold green]\n")
        crew = create_research_crew(topic)

        console.print("[bold green]Starting research crew...[/bold green]")
        console.print("[dim]Watch the agents collaborate below:\n[/dim]")

        # Retry logic for Groq rate limits (free tier: 12k TPM)
        max_retries = 3
        for attempt in range(max_retries):
            try:
                result = crew.kickoff()
                break
            except Exception as e:
                if "rate_limit" in str(e).lower() and attempt < max_retries - 1:
                    wait = 35 * (attempt + 1)
                    console.print(
                        f"\n[yellow]Rate limit hit. Waiting {wait}s before retry "
                        f"({attempt + 2}/{max_retries})...[/yellow]"
                    )
                    time.sleep(wait)
                    crew = create_research_crew(topic)
                else:
                    raise

        # Display results
        console.print()
        console.print(Panel("[bold green]Research Complete![/bold green]", border_style="green"))
        console.print()

        # Show the report in terminal
        report_text = str(result)
        console.print(Markdown(report_text))

        # Also save a copy with standard name
        from config.settings import OUTPUT_DIR
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        report_path = os.path.join(OUTPUT_DIR, "report.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_text)

        console.print()
        console.print(f"[bold green]Report saved to:[/bold green] {report_path}")

    except KeyboardInterrupt:
        console.print("\n[yellow]Research cancelled by user.[/yellow]")
        sys.exit(0)
    except Exception as e:
        error_msg = str(e).lower()
        if "rate_limit" in error_msg:
            console.print(
                "\n[bold red]Error:[/bold red] Groq API rate limit exceeded.\n"
                "[yellow]The free tier has limited tokens per minute/day.[/yellow]\n"
                "Options:\n"
                "  1. Wait a few minutes and try again\n"
                "  2. Upgrade to Groq Dev Tier at https://console.groq.com/settings/billing\n"
                "  3. Set GROQ_MODEL=llama-3.1-8b-instant in .env for a smaller model"
            )
        else:
            console.print(f"\n[bold red]Error:[/bold red] {e}")
            console.print("[dim]Check your API keys and network connection.[/dim]")
        sys.exit(1)


if __name__ == "__main__":
    run()
