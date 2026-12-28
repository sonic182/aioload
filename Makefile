
clear:
	-rm -r $(shell find . -name __pycache__) build dist .mypy_cache aioload.egg-info .eggs

build: clear
	python -m build

upload_pypi: build
	python -m twine upload dist/*
