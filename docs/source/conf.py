# Configuration file for the Sphinx documentation builder.

import os
import sys

# Путь к исходному коду
sys.path.insert(0, os.path.abspath('../..'))

# -- Project information -----------------------------------------------------
project = 'Metrics Server'
copyright = '2026, Алексей Кудряшов'
author = 'Алексей Кудряшов'
release = '1.0.0'
version = '1.0.0'

# Язык документации
language = 'ru'

# -- General configuration ---------------------------------------------------
extensions = [
    'sphinx.ext.autodoc',      # Автоматическая документация из docstring
    'sphinx.ext.napoleon',     # Поддержка Google/NumPy стиля
    'sphinx.ext.viewcode',     # Ссылки на исходный код
    'sphinx.ext.todo',         # Поддержка TODO заметок
    'sphinx.ext.intersphinx',  # Ссылки на другую документацию
]

# Пути для поиска шаблонов
templates_path = ['_templates']

# Список паттернов для исключения
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

# Настройки темы
html_theme_options = {
    'navigation_depth': 4,
    'sticky_navigation': True,
    'includehidden': True,
    'titles_only': False,
}

# -- Options for autodoc ----------------------------------------------------
autodoc_default_options = {
    'members': True,
    'member-order': 'bysource',
    'special-members': '__init__',
    'undoc-members': True,
    'show-inheritance': True,
}

# -- Options for napoleon ---------------------------------------------------
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = True
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = True
napoleon_use_admonition_for_notes = True
napoleon_use_admonition_for_references = True
napoleon_use_ivar = True
napoleon_use_param = True
napoleon_use_rtype = True

# -- Options for intersphinx ------------------------------------------------
# Правильный URL для Python документации (общий инвентарь)
intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
    # asyncio не нужен отдельно - он внутри python инвентаря
}