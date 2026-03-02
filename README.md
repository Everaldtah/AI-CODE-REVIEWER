# AI Code Reviewer (codereview)

🤖 AI-powered code review CLI tool that analyzes your code, detects issues, suggests improvements, and helps you write better software.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-0.1.0-orange.svg)

## ✨ Features

- 🔍 **Static Analysis** - Detect bugs, anti-patterns, and code smells
- 🐛 **Bug Detection** - AI-powered identification of potential bugs
- 🔒 **Security Scanning** - Find security vulnerabilities in your code
- ⚡ **Performance Tips** - Get suggestions for code optimization
- 📏 **Style Enforcement** - Check against best practices and conventions
- 📝 **Documentation Review** - Check code documentation quality
- 🎯 **Smart Suggestions** - AI-generated improvement recommendations
- 📊 **Review Reports** - Generate detailed review reports
- 🔗 **Git Integration** - Review commits, PRs, and diffs
- 🛠️ **Multi-Language** - Python, JavaScript, TypeScript, Java, Go, and more

## 🚀 Quick Start

### Installation

```bash
# Install from source
git clone https://github.com/Everaldtah/AI-CODE-REVIEWER.git
cd AI-CODE-REVIEWER
pip install -e .

# Or via pip (coming soon)
pip install codereview-ai
```

### Configuration

Set your AI provider API key:

```bash
# OpenAI
export OPENAI_API_KEY="your-key-here"

# Anthropic (Claude)
export ANTHROPIC_API_KEY="your-key-here"
```

## 📖 Usage

### Review a File

```bash
# Basic code review
codereview file src/main.py

# Review with specific focus
codereview file src/main.py --focus security,performance

# Get AI-powered suggestions
codereview file src/main.py --ai-suggestions
```

### Review Git Changes

```bash
# Review staged changes
codereview diff

# Review specific commit
codereview commit HEAD~1

# Review PR/MR
codereview pr --base main
```

### Security Scanning

```bash
# Security-focused review
codereview security --path src/

# Check for secrets/credentials
codereview secrets
```

### Performance Analysis

```bash
# Performance review
codereview performance src/

# Complexity analysis
codereview complexity --threshold 10
```

## 🛠️ Commands Reference

| Command | Description | Options |
|---------|-------------|---------|
| `codereview file` | Review a single file | `--focus`, `--ai-suggestions`, `--output` |
| `codereview diff` | Review staged/unstaged changes | `--staged`, `--unstaged` |
| `codereview commit` | Review a specific commit | `--hash`, `--detailed` |
| `codereview pr` | Review pull request | `--base`, `--head`, `--output` |
| `codereview security` | Security-focused review | `--path`, `--severity` |
| `codereview performance` | Performance analysis | `--path`, `--metrics` |
| `codereview complexity` | Code complexity check | `--threshold`, `--files` |
| `codereview style` | Style guide check | `--config`, `--fix` |
| `codereview docs` | Documentation review | `--path`, `--coverage` |
| `codereview report` | Generate review report | `--format`, `--template` |
| `codereview config` | Configure settings | `--provider`, `--api-key` |

## 🔧 Supported Languages

- **Python** - Full support with AST analysis
- **JavaScript/TypeScript** - ESLint-style checks + AI
- **Java** - Comprehensive Java review
- **Go** - Go-specific best practices
- **Rust** - Cargo and clippy integration
- **C/C++** - Static analysis + AI review
- **Ruby** - RuboCop-style + AI
- **More coming...**

## ⚙️ Configuration

### Config File

Stored in `~/.codereview/config.json`:

```json
{
  "provider": "openai",
  "model": "gpt-4",
  "max_tokens": 1500,
  "review_depth": "detailed",
  "auto_fix": false,
  "rules": {
    "max_line_length": 100,
    "max_function_length": 50,
    "max_cyclomatic_complexity": 10
  }
}
```

### Environment Variables

- `OPENAI_API_KEY` - OpenAI API key
- `ANTHROPIC_API_KEY` - Anthropic API key
- `CODEREVIEW_PROVIDER` - Default AI provider
- `CODEREVIEW_MODEL` - Default model

## 📊 Example Workflows

### 1. Pre-Commit Review

```bash
# Review staged changes before commit
codereview diff --ai-suggestions

# Fix issues automatically where possible
codereview diff --fix

# Commit if review passes
git commit -m "feat: add new feature"
```

### 2. PR Review

```bash
# Review feature branch against main
codereview pr --base main --feature feature/new-auth

# Generate PR review report
codereview pr --output review.md

# Check security specifically
codereview security --path src/auth/
```

### 3. CI/CD Integration

```bash
# Run in CI pipeline
codereview file src/ --fail-on-error --format json --output report.json

# Check complexity
codereview complexity --threshold 15 --fail-on-violation
```

## 🏗️ Architecture

```
codereview/
├── codereview/
│   ├── __init__.py
│   ├── cli.py              # Click CLI interface
│   ├── ai_provider.py      # AI provider abstractions
│   ├── code_parser.py      # Multi-language code parser
│   ├── analyzer.py         # Code analysis engine
│   ├── security_scanner.py # Security vulnerability scanner
│   ├── performance.py      # Performance analyzer
│   ├── complexity.py       # Complexity checker
│   ├── style_checker.py    # Style guide enforcement
│   ├── doc_checker.py      # Documentation reviewer
│   ├── report_generator.py # Report generation
│   └── config.py           # Configuration
├── tests/
├── templates/              # Report templates
├── requirements.txt
├── setup.py
└── README.md
```

## 🧪 Development

```bash
# Clone repo
git clone https://github.com/Everaldtah/AI-CODE-REVIEWER.git
cd AI-CODE-REVIEWER

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install -e .

# Run tests
pytest

# Run locally
codereview --help
```

## 🤝 Contributing

Contributions welcome! Please read our [Contributing Guide](CONTRIBUTING.md).

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI and Anthropic for AI APIs
- Tree-sitter for code parsing
- Bandit and Semgrep for security patterns

## 📞 Support

- 🐛 [Report Issues](https://github.com/Everaldtah/AI-CODE-REVIEWER/issues)
- 💡 [Request Features](https://github.com/Everaldtah/AI-CODE-REVIEWER/discussions)

---

Built with ❤️ by [Everald Labs](https://github.com/Everaldtah)

**Star ⭐ this repo if you find it helpful!**
