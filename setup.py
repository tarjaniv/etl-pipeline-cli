from setuptools import setup, find_packages

setup(
    name= "etl_tool",
    version= "0.1",
    packages= find_packages(),
    install_requires= [],
    entry_points= {
        "console_scripts" : [
            "etl-tool=etl_tool.cli:main",

        ],
    },
)