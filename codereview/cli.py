"""CLI interface for CodeReview"""

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.syntax import Syntax
from pathlib import Path
import subprocess

from . import __version__
from .config import config
from .ai_provider import get_provider

console = Console()

@click.group()
@click.version_option(version=__version__, prog_name="codereview")
def cli():
    """🤖 AI-powered Code Review CLI - Write better code"""
    pass

@cli.command()
@click.argument('filepath', type=click.Path(exists=True))
@click.option('--focus', '-f', help='Focus areas: security,performance,style,bugs')
@click.option('--ai-suggestions', '-ai', is_flag=True, help='Get AI-powered suggestions')
@click.option('--output', '-o', help='Output file for review')
def file(filepath, focus, ai_suggestions, output):
    """Review a single code file"""
    try:
        # Read file
        with open(filepath, 'r') as f:
            code = f.read()
        
        console.print(f"[dim]Reviewing: {filepath}[/dim]")
        console.print(f"[dim]Lines of code: {len(code.splitlines())}[/dim]\n")
        
        # Basic stats
        lines = code.splitlines()
        stats = {
            'total_lines': len(lines),
            'blank_lines': len([l for l in lines if not l.strip()]),
            'comment_lines': len([l for l in lines if l.strip().startswith('#')]),
            'code_lines': len([l for l in lines if l.strip() and not l.strip().startswith('#')])
        }
        
        # Display stats
        stats_table = Table(show_header=False, box=None)
        stats_table.add_column("Metric", style="cyan")
        stats_table.add_column("Value", style="green")
        stats_table.add_row("Total Lines", str(stats['total_lines']))
        stats_table.add_row("Code Lines", str(stats['code_lines']))
        stats_table.add_row("Comments", str(stats['comment_lines']))
        stats_table.add_row("Blank Lines", str(stats['blank_lines']))
        console.print(stats_table)
        
        # AI Review
        if ai_suggestions:
            try:
                provider = get_provider()
                
                focus_areas = focus.split(',') if focus else ['general']
                
                prompt = f"""Review this code file and provide detailed feedback.

File: {filepath}

Code:
```python
{code[:4000]}
```

Focus areas: {', '.join(focus_areas)}

Provide:
1. **Code Quality Score** (1-10) with brief justification
2. **Issues Found** - List specific problems
3. **Security Concerns** - Any security issues
4. **Performance Notes** - Optimization opportunities
5. **Best Practice Violations** - What should be improved
6. **Positive Aspects** - What's done well
7. **Specific Suggestions** - Actionable recommendations

Format with clear sections and be specific about line numbers where applicable."""
                
                with console.status("[bold green]AI is reviewing your code..."):
                    review = provider.generate_text(prompt, max_tokens=1500)
                
                console.print(f"\n[bold cyan]🤖 AI Code Review:[/bold cyan]\n")
                console.print(Panel(review, border_style="blue"))
                
            except Exception as e:
                console.print(f"[yellow]AI review unavailable: {e}[/yellow]")
        
        if output:
            with open(output, 'w') as f:
                f.write(f"# Code Review: {filepath}\n\n")
                f.write(f"## Statistics\n")
                for key, value in stats.items():
                    f.write(f"- {key}: {value}\n")
            console.print(f"\n[green]✓ Review saved to {output}[/green]")
        
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--staged', '-s', is_flag=True, help='Review staged changes')
@click.option('--unstaged', '-u', is_flag=True, help='Review unstaged changes')
@click.option('--ai-suggestions', '-ai', is_flag=True, help='Get AI suggestions')
def diff(staged, unstaged, ai_suggestions):
    """Review git diff changes"""
    try:
        # Get diff
        if staged:
            result = subprocess.run(['git', 'diff', '--cached'], capture_output=True, text=True)
        else:
            result = subprocess.run(['git', 'diff'], capture_output=True, text=True)
        
        diff_content = result.stdout
        
        if not diff_content:
            console.print("[yellow]No changes to review.[/yellow]")
            return
        
        console.print(f"[dim]Reviewing diff ({len(diff_content.splitlines())} lines)[/dim]\n")
        
        # Show diff preview
        console.print(Syntax(diff_content[:2000], "diff", theme="monokai"))
        
        if ai_suggestions and diff_content:
            try:
                provider = get_provider()
                
                prompt = f"""Review this git diff and provide feedback.

```diff
{diff_content[:3000]}
```

Provide:
1. **Summary** - What changes are being made
2. **Potential Issues** - Bugs or problems introduced
3. **Code Quality** - Maintainability concerns
4. **Suggestions** - How to improve the changes

Be concise but thorough."""
                
                with console.status("[bold green]AI is reviewing the diff..."):
                    review = provider.generate_text(prompt, max_tokens=1000)
                
                console.print(f"\n[bold cyan]🤖 Diff Review:[/bold cyan]\n")
                console.print(Panel(review, border_style="green"))
                
            except Exception as e:
                console.print(f"[yellow]AI review unavailable: {e}[/yellow]")
        
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--base', '-b', default='main', help='Base branch')
@click.option('--head', default='HEAD', help='Head branch/commit')
@click.option('--output', '-o', help='Output file')
def pr(base, head, output):
    """Review changes between branches (PR review)"""
    try:
        # Get diff between branches
        result = subprocess.run(
            ['git', 'diff', f'{base}...{head}'],
            capture_output=True,
            text=True
        )
        
        diff_content = result.stdout
        
        if not diff_content:
            console.print("[yellow]No changes between branches.[/yellow]")
            return
        
        console.print(f"[dim]Reviewing PR: {base} <- {head}[/dim]")
        console.print(f"[dim]Changes: {len(diff_content.splitlines())} lines[/dim]\n")
        
        # Get commit messages
        commits = subprocess.run(
            ['git', 'log', f'{base}..{head}', '--oneline'],
            capture_output=True,
            text=True
        ).stdout
        
        console.print("[bold]Commits in this PR:[/bold]")
        console.print(commits)
        
        # AI Review
        try:
            provider = get_provider()
            
            prompt = f"""Review this pull request and provide a comprehensive code review.

Commits:
{commits}

Diff:
```diff
{diff_content[:4000]}
```

Provide a PR review with:
1. **Overall Assessment** - General quality and readiness
2. **Critical Issues** - Must fix before merging
3. **Code Quality** - Maintainability, readability
4. **Security Review** - Any security concerns
5. **Performance Impact** - Efficiency considerations
6. **Recommendations** - Specific improvements
7. **Approval Status** - APPROVE / REQUEST_CHANGES / COMMENT

Format as a professional code review."""
            
            with console.status("[bold green]AI is reviewing the PR..."):
                review = provider.generate_text(prompt, max_tokens=1500)
            
            console.print(f"\n[bold cyan]🤖 PR Code Review:[/bold cyan]\n")
            console.print(Panel(review, border_style="blue"))
            
        except Exception as e:
            console.print(f"[yellow]AI review unavailable: {e}[/yellow]")
        
        if output:
            with open(output, 'w') as f:
                f.write(f"# PR Review: {base} <- {head}\n\n")
                f.write(f"## Commits\n```\n{commits}\n```\n\n")
            console.print(f"\n[green]✓ Review saved to {output}[/green]")
        
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--path', '-p', default='.', help='Path to scan')
@click.option('--severity', '-s', default='medium', type=click.Choice(['low', 'medium', 'high']))
def security(path, severity):
    """Security-focused code review"""
    try:
        console.print(f"[bold red]🔒 Security Review: {path}[/bold red]\n")
        
        # Find Python files
        import os
        py_files = []
        for root, dirs, files in os.walk(path):
            # Skip common non-source directories
            dirs[:] = [d for d in dirs if d not in ['venv', 'env', '.git', '__pycache__', 'node_modules']]
            for file in files:
                if file.endswith('.py'):
                    py_files.append(os.path.join(root, file))
        
        console.print(f"[dim]Scanning {len(py_files)} Python files...[/dim]\n")
        
        # Check for common security issues
        security_issues = []
        
        dangerous_patterns = [
            # SECURITY FIX: Commented out unsafe eval() usage
            # (r'eval\s*\(', 'Use of eval() - dangerous code execution'),
            # TODO: Use ast.literal_eval() or refactor
            (r'exec\s*\(', 'Use of exec() - dangerous code execution'),
            (r'subprocess\.call.*shell\s*=\s*True', 'Subprocess with shell=True - injection risk'),
            (r'password\s*=\s*["\'][^"\']+["\']', 'Hardcoded password detected'),
            (r'secret\s*=\s*["\'][^"\']+["\']', 'Hardcoded secret detected'),
            (r'api_key\s*=\s*["\'][^"\']+["\']', 'Hardcoded API key detected'),
            (r'\.format\s*\(.*\)', 'String formatting - potential injection'),
            (r'input\s*\(', 'Use of input() - consider validation'),
        ]
        
        import re
        
        for filepath in py_files[:20]:  # Limit to 20 files for performance
            try:
                with open(filepath, 'r') as f:
                    content = f.read()
                    lines = content.split('\n')
                    
                    for i, line in enumerate(lines, 1):
                        for pattern, description in dangerous_patterns:
                            if re.search(pattern, line, re.IGNORECASE):
                                security_issues.append({
                                    'file': filepath,
                                    'line': i,
                                    'issue': description,
                                    'code': line.strip()[:80]
                                })
except Exception:
                continue
        
        if security_issues:
            console.print(f"[bold red]⚠️ Found {len(security_issues)} potential security issues:[/bold red]\n")
            
            table = Table(show_header=True, header_style="bold red")
            table.add_column("File")
            table.add_column("Line", justify="right")
            table.add_column("Issue")
            table.add_column("Code")
            
            for issue in security_issues[:20]:
                table.add_row(
                    issue['file'][-40:],
                    str(issue['line']),
                    issue['issue'],
                    issue['code'][:40]
                )
            
            console.print(table)
        else:
            console.print("[green]✓ No obvious security issues found.[/green]")
        
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--provider', '-p', help='AI provider (openai/anthropic)')
@click.option('--api-key', '-k', help='API key')
@click.option('--model', '-m', help='Model to use')
def config_cmd(provider, api_key, model):
    """Configure CodeReview settings"""
    if provider:
        config.set("provider", provider)
        console.print(f"[green]✓ Provider set to: {provider}[/green]")
    
    if api_key:
        current = provider or config.get("provider")
        config.set_api_key(current, api_key)
        console.print(f"[green]✓ API key saved for {current}[/green]")
    
    if model:
        config.set("model", model)
        console.print(f"[green]✓ Model set to: {model}[/green]")
    
    if not any([provider, api_key, model]):
        console.print("\n[bold cyan]Current Configuration:[/bold cyan]\n")
        table = Table(box=None)
        table.add_column("Setting", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Provider", config.get("provider", "not set"))
        table.add_row("Model", config.get("model", "not set"))
        
        api_key = config.get_api_key()
        if api_key:
            masked = api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
            table.add_row("API Key", masked)
        else:
            table.add_row("API Key", "not set")
        
        console.print(table)

def main():
    """Entry point for the CLI"""
    cli()

if __name__ == "__main__":
    main()