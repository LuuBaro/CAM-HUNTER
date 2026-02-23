import os
import sys
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from core.scanner import CamScanner
import pyfiglet

console = Console()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_banner():
    banner = pyfiglet.figlet_format("CAM-HUNTER", font="slant")
    console.print(Panel(banner, style="bold green", subtitle="Windows Port v1.2"))
    console.print("[bold cyan]Search publicly available IP cameras by various filters.[/bold cyan]")
    console.print("[dim white]Educational purpose only. Don't be a creep.[/dim white]\n")

def main():
    scanner = CamScanner()
    
    while True:
        clear_screen()
        show_banner()
        
        table = Table(title="📌 MENU", border_style="bright_blue", header_style="bold magenta")
        table.add_column("Key", style="cyan", justify="center")
        table.add_column("Category", style="white")
        table.add_column("Example", style="dim")
        
        table.add_row("1", "Country", "VN, US, RU, JP")
        table.add_row("2", "Manufacturer", "Axis, Sony, Panasonic")
        table.add_row("3", "Timezone", "Asia/Saigon, Europe/Berlin")
        table.add_row("4", "Location/Tag", "Restaurant, Park, Kitchen")
        table.add_row("5", "Domain Hunting", "Search cam by domains (no-ip, duckdns)")
        table.add_row("0", "Exit", "")
        
        console.print(table)
        
        choice = Prompt.ask("Select an option", choices=["0", "1", "2", "3", "4", "5"])
        
        if choice == "0":
            console.print("[bold yellow]Stopping Hunter... Bye![/bold yellow]")
            break
            
        elif choice == "1":
            country = Prompt.ask("Enter Country Code").upper()
            pages = int(Prompt.ask("Pages", default="3"))
            results = scanner.scan_by_country(country, max_pages=pages)
            handle_results(results, f"country_{country}", scanner)
            
        elif choice == "2":
            manufacturer = Prompt.ask("Enter Manufacturer")
            pages = int(Prompt.ask("Pages", default="3"))
            results = scanner.scan_by_manufacturer(manufacturer, max_pages=pages)
            handle_results(results, f"manufacturer_{manufacturer}", scanner)

        elif choice == "3":
            console.print("[dim]Format: Region/City (e.g. Asia/Saigon, Europe/Berlin)[/dim]")
            tz = Prompt.ask("Enter Timezone")
            pages = int(Prompt.ask("Pages", default="3"))
            results = scanner.scan_by_timezone(tz, max_pages=pages)
            handle_results(results, f"timezone_{tz.replace('/', '_')}", scanner)

        elif choice == "4":
            console.print("[dim]Tags: Restaurant, Office, Beach, Traffic, etc.[/dim]")
            tag = Prompt.ask("Enter Tag")
            pages = int(Prompt.ask("Pages", default="3"))
            results = scanner.scan_by_location(tag, max_pages=pages)
            handle_results(results, f"tag_{tag}", scanner)

        elif choice == "5":
            keyword = Prompt.ask("Enter Domain Keyword (e.g. Vietnam, DVR, Axis)")
            results = scanner.scan_domains(keyword)
            handle_results(results, f"domains_{keyword}", scanner)
    
def handle_results(results, prefix, scanner):
    # Filter out garbage results (icons, common web scripts, host site)
    garbage = ["apple-touch-icon", "google", "insecam", "pagead", "html5shiv", "favicon", "css", "js", "png", "jpg"]
    filtered = []
    for r in results:
        if not any(g in r.lower() for g in garbage):
            filtered.append(r)
    results = filtered

    if not results:
        console.print("\n[bold red][-] No valid cameras found in this scan.[/bold red]")
    else:
        results = sorted(list(set(results)))
        console.print(f"\n[bold green][+] Found {len(results)} potential target(s)![/bold green]")
        
        if not os.path.exists("output"):
            os.makedirs("output")
            
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filename = f"output/{prefix}_{timestamp}.txt"
        
        with open(filename, "w") as f:
            for link in results:
                f.write(f"{link}\n")
        
        console.print(Panel(f"Full results saved to: [bold white]{filename}[/bold white]", style="green"))
        
        sample_size = min(15, len(results))
        res_table = Table(title=f"Sample Results (First {sample_size})", border_style="dim")
        res_table.add_column("No.", justify="right", style="dim")
        res_table.add_column("Address", style="bold blue")
        
        for i, link in enumerate(results[:sample_size], 1):
            res_table.add_row(str(i), link)
            
        console.print(res_table)
        
        if Confirm.ask("\nDo you want to check for weak security (default passwords) on these targets?"):
            console.print("[yellow]Checking... this may take a moment (Top 5).[/yellow]")
            sec_table = Table(title="Security Status", border_style="red")
            sec_table.add_column("Address", style="blue")
            sec_table.add_column("Status", style="bold yellow")
            
            for link in results[:5]:
                status = scanner.check_security(link)
                sec_table.add_row(link, status)
            console.print(sec_table)

    Prompt.ask("\n[bold cyan]Press Enter to return to menu[/bold cyan]")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted by user.[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red][!] Critical Error: {e}[/red]")
        sys.exit(1)
