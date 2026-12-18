from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="file-organizer-cli",
    version="1.0.0",
    author="Security Toolkit Pro",
    author_email="gilmend97@gmail.com",
    description="Organize files by type automatically - CLI tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/PantaClementino/web-security-blog",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Topic :: Utilities",
    ],
    python_requires=">=3.6",
    entry_points={
        'console_scripts': [
            'file-organizer=file_organizer.cli:main',
        ],
    },
)
