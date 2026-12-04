# -*- coding: utf-8 -*-
#
# Configuration file for the Sphinx documentation builder.
#
# This file does only contain a selection of the most common options. For a
# full list see the documentation:
# https://www.sphinx-doc.org/en/master/config

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
# import os
# import sys
# sys.path.insert(0, os.path.abspath('.'))


# -- Project information -----------------------------------------------------

import datetime
import os


project = u'Dockstore'
copyright = f'2021-{datetime.date.today().year}, OICR, and UCSC'
author = u'OICR, UCSC'

# The short X.Y version
version = u''
# The full version, including alpha/beta/rc tags
release = u''


# -- General configuration ---------------------------------------------------

# If your documentation needs a minimal Sphinx version, state it here.
#
# needs_sphinx = '1.0'

# https://github.com/sphinx-doc/sphinx/issues/7369 403 blocks by support.orcid.org
user_agent = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = ['myst_parser', 'sphinxcontrib.discourse']

linkcheck_anchors = False
linkcheck_retries = 5
linkcheck_report_timeouts_as_broken = False
linkcheck_ignore = [
    'http://localhost:8080/ga4gh/wes/v1', 'https://support.orcid.org/hc/en-us/articles/360006894754-Edit-works',
    'https://dx.doi.org/10.12688/f1000research.10137.1', 'https://dockstore.org/api/',
    'https://dockstore.org:8443/', 'https://support.terra.bio/hc/en-us/sections/360007274612/',
    'https://docs.snyk.io/getting-started/getting-started-snyk-products/getting-started-snyk-open-source',
    'https://software.broadinstitute.org/firecloud/',
    'https://sysdig.com/blog/detecting-cryptojacking/',
    'https://terra.bio/',
    'https://terra.bio',
    'https://info.orcid.org/what-is-orcid/',
    'https://support.orcid.org/hc/en-us/articles/360006894754-Edit-works',
    'https://doi.org/10.12688/f1000research.10137.1',
    'https://doi.org/10.7490/f1000research.1116584.1',
    'https://doi.org/10.7490/f1000research.1117142.1',
    'https://doi.org/10.7490/f1000research.1118245.1',
    'https://doi.org/10.7490/f1000research.1118300.1',
    'launch-with/anvil-launch-with.html', 'launch-with/cavatica-launch-with.html', 'launch-with/dnanexus-launch-with.html', 'launch-with/cgc-launch-with.html',
    'launch-with/galaxy-launch-with.html', 'launch-with/seqera-platform-launch-with.html', 'launch-with/terra-launch-with.html',
    'launch-with/google-colab-launch-with.html', 'launch-with/github-codespaces-launch-with.html', 'launch-with/mybinder-launch-with.html',
    'https://doi.org/*',
    'https://www.ucsc.edu',
    # Confusing, linkcheck and curl report expired cert, but cert date is correct in browser
    'https://support.orcid.org/hc/en-us/articles/360006971593-Do-you-have-more-than-one-account',
    # elwazi cert expired, remove when renewed
    'https://elwazi.org/',
    'https://blog.dnastack.com/introducing-workflows-the-new-standard-in-cloud-bioinformatics-787a59b1d5c6',
    # These links works but the CircleCI client gets denied
    'https://mybinder.org/',
    'https://bcc2020.sched.com/event/c4pR/reproducible-analysis-in-the-cloud-with-dockstore-and-terra',
    'https://bcc2020.sched.com/event/c46B/dockstore-fundamentals-introduction-to-docker-and-descriptors-for-reproducible-analysis',
    # TODO remove after AGC ticket is done #5926
    'https://aws.github.io/amazon-genomics-cli/docs/getting-started/installation/',
    'https://aws.github.io/amazon-genomics-cli/docs/getting-started/',
    'https://aws.github.io/amazon-genomics-cli/docs/concepts/data/',
    'https://aws.github.io/amazon-genomics-cli',
    # sphinx reports
    'https://www.go-fair.org/fair-principles/',
    # sometimes hangs on the cloudflare check
    'https://bioportal.bioontology.org/ontologies/EDAM',
    # medium acting up
    'https://medium.com/dockstore',
    'https://medium.com/better-programming/how-to-version-your-docker-images-1d5c577ebf54',
    'https://medium.com/dockstore/dockstore-partners-with-aws-agc-to-make-launching-workflows-quick-and-easy-7213510dabd8',
    # also biocontainers, wtf
    'https://biocontainers.pro/#/registry',
    # looks like all the zenodo links banned our user agent, but it doesn't make sense to find an alternative
    'https://about.zenodo.org/',
    'https://zenodo.org',
    'https://zenodo.org/badge/DOI/10.5281/zenodo.18318753.svg',
    'https://zenodo.org/account/settings/github/',
    'https://zenodo.org/communities/dockstore'
    ]


# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# The suffix(es) of source filenames.
# You can specify multiple suffix as a list of string:
#
# source_suffix = ['.rst', '.md']
#
# Note that because we have the myst_parser extension, .md files we will
# be rendered too, even though they are not listed below
source_suffix = '.rst'

# https://github.com/executablebooks/MyST-Parser/issues/519/
myst_heading_anchors = 4

# The master toctree document.
master_doc = 'index'

# The language for content autogenerated by Sphinx. Refer to documentation
# for a list of supported languages.
#
# This is also used if you do content translation via gettext catalogs.
# Usually you set "language" from the command line for these cases.
language = 'en'

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = [u'_build', 'Thumbs.db', '.DS_Store', '_attic/*']

# The name of the Pygments (syntax highlighting) style to use.
pygments_style = None


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'
html_theme_options = {
	'logo_only' : True,
	'display_version' : True,
	'style_external_links' : True,
}

# Theme options are theme-specific and customize the look and feel of a theme
# further.  For a list of options available for each theme, see the
# documentation.
#
# html_theme_options = {}

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']

# Custom sidebar templates, must be a dictionary that maps document names
# to template names.
#
# The default sidebars (for documents that don't match any pattern) are
# defined by theme itself.  Builtin themes are using these templates by
# default: ``['localtoc.html', 'relations.html', 'sourcelink.html',
# 'searchbox.html']``.
#
# html_sidebars = {}
html_logo = 'assets/images/Dockstore-Documentation-horizontal-white.png'

# Set canonical URL from the Read the Docs Domain
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")

html_context = {
    "display_github": True, # Integrate GitHub
    "github_user": "dockstore", # Username
    "github_repo": "dockstore-documentation", # Repo name
    "github_version": "develop", # Version
    "conf_py_path": "/docs/", # Path in the checkout to the docs root
}

html_context["READTHEDOCS"] = False

# Tell Jinja2 templates the build is running on Read the Docs
if os.environ.get("READTHEDOCS", "") == "True":
    html_context["READTHEDOCS"] = True


# -- Options for HTMLHelp output ---------------------------------------------

# Output file base name for HTML help builder.
htmlhelp_basename = 'Dockstoredoc'


# -- Options for LaTeX output ------------------------------------------------

latex_elements = {
    # The paper size ('letterpaper' or 'a4paper').
    #
    # 'papersize': 'letterpaper',

    # The font size ('10pt', '11pt' or '12pt').
    #
    # 'pointsize': '10pt',

    # Additional stuff for the LaTeX preamble.
    #
    # 'preamble': '',

    # Latex figure (float) alignment
    #
    # 'figure_align': 'htbp',
}

# Grouping the document tree into LaTeX files. List of tuples
# (source start file, target name, title,
#  author, documentclass [howto, manual, or own class]).
latex_documents = [
    (master_doc, 'Dockstore.tex', u'Dockstore Documentation',
     u'OICR, UCSC', 'manual'),
]


# -- Options for manual page output ------------------------------------------

# One entry per manual page. List of tuples
# (source start file, name, description, authors, manual section).
man_pages = [
    (master_doc, 'dockstore', u'Dockstore Documentation',
     [author], 1)
]


# -- Options for Texinfo output ----------------------------------------------

# Grouping the document tree into Texinfo files. List of tuples
# (source start file, target name, title, author,
#  dir menu entry, description, category)
texinfo_documents = [
    (master_doc, 'Dockstore', u'Dockstore Documentation',
     author, 'Dockstore', 'One line description of project.',
     'Miscellaneous'),
]

# -- Options for Epub output -------------------------------------------------

# Bibliographic Dublin Core info.
epub_title = project

# The unique identifier of the text. This can be a ISBN number
# or the project homepage.
#
# epub_identifier = ''

# A unique identification for the text.
#
# epub_uid = ''

# A list of files that should not be packed into the epub file.
epub_exclude_files = ['search.html']

discourse_url = 'https://discuss.dockstore.org/'

def setup(app):
    app.add_css_file('css/extra.css')
