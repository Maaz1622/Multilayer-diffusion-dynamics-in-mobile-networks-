from setuptools import setup, find_packages

setup(
    name="multilayer_diffusion",
    version="1.0.0",
    description="Multi-layer diffusion dynamics analysis on the SocioPatterns High School 2013 dataset",
    author="Muhammad Mahaz Khan",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "networkx>=3.0",
        "pandas>=1.5",
        "numpy>=1.23",
        "matplotlib>=3.6",
        "scipy>=1.9",
    ],
    python_requires=">=3.9",
)
