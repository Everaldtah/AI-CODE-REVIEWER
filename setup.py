from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="codereview-ai",
    version="0.1.0",
    author="Everald Labs",
    author_email="everald@everaldlabs.com",
    description="AI-powered code review CLI tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Everaldtah/AI-CODE-REVIEWER",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Quality Assurance",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "codereview=codereview.cli:main",
        ],
    },
    keywords="code review, ai, static analysis, security, cli, developer tools",
    project_urls={
        "Bug Reports": "https://github.com/Everaldtah/AI-CODE-REVIEWER/issues",
        "Source": "https://github.com/Everaldtah/AI-CODE-REVIEWER",
        "Documentation": "https://github.com/Everaldtah/AI-CODE-REVIEWER#readme",
    },
)