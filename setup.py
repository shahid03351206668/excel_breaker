from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in excel_breaker/__init__.py
from excel_breaker import __version__ as version

setup(
	name="excel_breaker",
	version=version,
	description="Excel Breaker",
	author="Codes Soft",
	author_email="shahid@codessoft.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
