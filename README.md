# Image Processing Toolkit (PyPI Package) 📦

Modular Python library for image transformation and analysis, structured for package distribution via Pip

[![PyPI](https://img.shields.io/badge/PyPI-Package-3775A9?logo=pypi&logoColor=white)](https://pypi.org/)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Build](https://img.shields.io/badge/Build-Passing-brightgreen?logo=github-actions&logoColor=white)]()
[![Library](https://img.shields.io/badge/Type-Library-orange)]()

## Instalação

Use o gerenciador de pacotes [pip](https://pip.pypa.io/en/stable/) para instalar o pacote image_processing

```bash
pip install image_processing
```

## Utilização

```python
from image_processing.utils import io, plot
from image_processing.processing import combination, transformation

image1 = io.read_image("caminho/para/imagem1.jpg")
image2 = io.read_image("caminho/para/imagem2.jpg")

plot.plot_image(image1)
plot.plot_image(image2)

result = combination.find_difference(image1, image2)
plot.plot_image(result)
```

## Autor
Felipe da Silva Spinola

## Licença
[MIT](https://choosealicense.com/licenses/mit/)
