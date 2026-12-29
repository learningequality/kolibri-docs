# -*- coding: utf-8 -*-
#
# Kolibri 'user docs' documentation build configuration file
#
# This file is execfile()d with the current directory set to its containing dir.


import os
import sys
from datetime import datetime

# import sphinx_rtd_theme
from sphinx.builders.html import StandaloneHTMLBuilder

# IMPORTANT! KEEP THIS UPDATED TO REFLECT WHICH VERSION THESE DOCS ARE WRITTEN
# FOR! DO NOT LET THEM BE TARGETTED AT MORE THAN ONE MINOR SERIES!
# I.E.: 0.1.x -- important to add 'dev' suffix for docs targetting development
# series.
DISPLAY_VERSION = "0.20"


# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
cwd = os.getcwd()
# parent = os.path.dirname(cwd)
# sys.path.insert(0, os.path.abspath(parent))

extensions = [
    "sphinx.ext.todo",
#    "sphinx.ext.autodoc",
#    "sphinx_rtd_theme",
    "notfound.extension",
]

builddir = os.path.join(cwd, "_build")

# Add any paths that contain templates here, relative to this directory.
templates_path = ["_templates"]


# -- General configuration -----------------------------------------------------

linkcheck_ignore = [
    "https://groups.google.com/a/learningequality.org/forum/#!forum/dev",
    "http://127.0.0.1:8080",
    "https://www.kiwix.org",
    "https://twitter.com/LearnEQ/",
    "https://www.raspberrypi.org/software/operating-systems/#raspberry-pi-os-32-bit",
    "https://www.raspberrypi.com/documentation/computers/getting-started.html",
    "https://blog.learningequality.org/",
]

# Where to find translated image files
figure_language_filename = "{path}{language}/{basename}{ext}"

# The suffix(es) of source filenames.
# You can specify multiple suffix as a list of string:
source_suffix = [".rst", ".md"]

# The master toctree document.
master_doc = "index"

# General information about the project.
project = u"Kolibri"
copyright = u"{year:d}, Learning Equality".format(year=datetime.now().year)

# The version info for the project you're documenting, acts as replacement for
# |version| and |release|, also used in various other places throughout the
# built documents.
#
# The short X.Y version.
version = DISPLAY_VERSION
# The full version, including alpha/beta/rc tags.
release = DISPLAY_VERSION


# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
exclude_patterns = ["_build", "**/_*.rst"]

# The name of the Pygments (syntax highlighting) style to use.
pygments_style = "sphinx"


# -- Options for HTML output ---------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
# html_theme = "default"
# on_rtd = os.environ.get("READTHEDOCS", None) == "True"


html_theme = "furo"
# html_theme_path = [".", sphinx_rtd_theme.get_html_theme_path()]

# Theme options are theme-specific and customize the look and feel of a theme
# further.  For a list of options available for each theme, see the
# documentation.
html_theme_options = {
    "sidebar_hide_name": True,
    "light_css_variables": {
#        "color-background-secondary": "#fff3cc30",
        "color-link": "#4368F5",
    },
}

# Add any paths that contain custom themes here, relative to this directory.
# html_theme_path = []

# The name for this set of Sphinx documents.  If None, it defaults to
# "<project> v<release> documentation".
html_title = "Kolibri User Guide"

# A shorter title for the navigation bar.  Default is the same as html_title.
# html_short_title = None

# The name of an image file (relative to this directory) to place at the top
# of the sidebar.
html_logo = "logo.png"

# The name of an image file (within the static path) to use as favicon of the
# docs.  This file should be a Windows icon file (.ico) being 16x16 or 32x32
# pixels large.
html_favicon = "logo.ico"

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ["_static"]

html_css_files = [
         'theme_overrides.css',  # custom stylesheet
]

# Add any extra paths that contain custom files (such as robots.txt or
# .htaccess) here, relative to this directory. These files are copied
# directly to the root of the documentation.
html_extra_path = ["extras"]

# If not '', a 'Last updated on:' timestamp is inserted at every page bottom,
# using the given strftime format.
html_last_updated_fmt = "%b %d, %Y"

# If true, SmartyPants will be used to convert quotes and dashes to
# typographically correct entities.
# html_use_smartypants = True

# If true, links to the reST sources are added to the pages.
html_show_sourcelink = False

# If true, "Created using Sphinx" is shown in the HTML footer. Default is True.
html_show_sphinx = False

# If true, "(C) Copyright ..." is shown in the HTML footer. Default is True.
html_show_copyright = False

# Output file base name for HTML help builder.
htmlhelp_basename = "kolibri-user"

# Add replacement codes for Kolibri design system icons
rst_prolog = """
.. role:: raw-html(raw)
     :format: html

.. |br| replace:: :raw-html:`<br /><br />`
.. |nbrs| replace:: :raw-html:`&nbsp;`
.. |version| replace:: DISPLAY_VERSION_PLACEHOLDER
.. |version-b| replace:: :raw-html:`<strong>DISPLAY_VERSION_PLACEHOLDER</strong>`


"""
# The |version| and |version-b| substitutions always follow DISPLAY_VERSION.
rst_prolog = rst_prolog.replace("DISPLAY_VERSION_PLACEHOLDER", DISPLAY_VERSION)

with open("./rstIconReplacements.txt") as f:
    replacements = f.read()
    rst_prolog += "\n" + replacements


# Apr 5th: directive to allow .gif use for HTML docs with .png fallback for latexpdf
StandaloneHTMLBuilder.supported_image_types = [
    "image/svg+xml",
    "image/gif",
    "image/png",
    "image/jpeg",
]


# -- Options for manual page output --------------------------------------------

# One entry per manual page. List of tuples
# (source start file, name, description, authors, manual section).
man_pages = [("index", "kolibri", u"Kolibri Documentation", [u"Learning Equality"], 1)]

# If true, show URL addresses after external links.
# man_show_urls = False


# -- I18N ----------------------------------------------------------------------

# The language for content autogenerated by Sphinx. Refer to documentation
# for a list of supported languages.
# language = None

locale_dirs = [
    os.path.join(os.getcwd(), "locale", "docs"),
]

def configure_arabic_pdf(config):
    # pdfLaTeX cannot typeset the Arabic docs, so use LuaLaTeX for them
    config.latex_engine = "lualatex"
    config.latex_use_xindy = False  # Read the Docs runs makeindex
    config.latex_elements = dict(
        config.latex_elements,
        # Babel goes in "fontpkg": with the "babel" key, Sphinx also adds the
        # "arabic" class option, which loads pdfLaTeX-only packages
        babel="",
        polyglossia="",
        fontpkg=r"""
\usepackage[bidi=basic, layout=sectioning.tabular.lists]{babel}
\babelprovide[import, main]{arabic}
\babelfont{rm}[Renderer=HarfBuzz]{Amiri}
\babelfont{sf}[Renderer=HarfBuzz]{Amiri}
\babelfont{tt}[Renderer=HarfBuzz, Scale=0.85]{DejaVu Sans Mono}
""",
    )


def configure_hindi_pdf(config):
    # pdfLaTeX cannot typeset Devanagari, so use LuaLaTeX for the Hindi docs
    config.latex_engine = "lualatex"
    config.latex_use_xindy = False  # Read the Docs runs makeindex
    config.latex_elements = dict(
        config.latex_elements,
        babel="",
        polyglossia="",
        fontpkg=r"""
\usepackage[layout=sectioning]{babel}
\babelprovide[import, main]{hindi}
\directlua{
  luaotfload.add_fallback("latinserif", {"Noto Serif:mode=harf;"})
  luaotfload.add_fallback("latinsans", {"Noto Sans:mode=harf;"})
  luaotfload.add_fallback("devamono", {"Noto Sans Devanagari:mode=harf;script=dev2;"})
}
\babelfont{rm}[Renderer=HarfBuzz, RawFeature={fallback=latinserif}]{Noto Serif Devanagari}
\babelfont{sf}[Renderer=HarfBuzz, RawFeature={fallback=latinsans}]{Noto Sans Devanagari}
\babelfont{tt}[Renderer=HarfBuzz, RawFeature={fallback=devamono}, Scale=0.85]{DejaVu Sans Mono}
""",
        # makeindex cannot group Devanagari entries, so the PDF has no index
        makeindex="",
        printindex="",
        # url.sty sets addresses in math mode, where the Latin fallback does not apply
        preamble=config.latex_elements["preamble"] + r"\urlstyle{tt}",
    )


# Translations reviewed by a native speaker. All other languages show a notice
# saying that they were translated with the help of AI: add a language here once
# its review is done.
reviewed_languages = ["en", "es"]
contact_email = "i18nteam@learningequality.org"


def add_review_notice(config):
    """Set the notice for the HTML footer and return the one for the PDF cover."""
    from sphinx.locale import _

    language = (config.language or "en").split("_")[0]
    if language in reviewed_languages:
        return ""

    text = str(
        _(
            "This user guide was translated with the help of AI and has not yet "
            "been reviewed by a native speaker. If you notice something unclear "
            "or incorrect, please let us know at %s."
        )
    )
    link = '<a href="mailto:{0}">{0}</a>'.format(contact_email)
    config.html_context = dict(config.html_context, review_notice=text % link)
    return text % (r"\textup{\href{mailto:%s}{%s}}" % (contact_email, contact_email))


def translate_pdf_cover(config):
    # Cover page and PDF properties, translated in each language's sphinx.po
    from sphinx.locale import _

    title = str(_("Kolibri User Guide"))
    publisher = str(_("Published by Learning Equality"))
    link = r"\textup{\href{https://learningequality.org}{learningequality.org}}"
    more_info = str(_("More information available at %s")) % link

    cover = config.latex_elements["maketitle"]
    cover = cover.replace("@TITLE@", title)
    cover = cover.replace("@PUBLISHER@", publisher)
    cover = cover.replace("@MORE_INFO@", more_info)
    cover = cover.replace("@REVIEW_NOTICE@", add_review_notice(config))
    config.latex_elements = dict(config.latex_elements, maketitle=cover)
    config.latex_documents = [
        (start, target, title, publisher) + tuple(rest)
        for start, target, _title, _author, *rest in config.latex_documents
    ]


def translate_html_title(app, config):
    from sphinx.locale import _

    config.html_title = str(_("Kolibri User Guide"))
    if config.language == "hi":
        configure_hindi_pdf(config)
        config.html_last_updated_fmt = "%-d %B %Y"
    if config.language == "ar":
        configure_arabic_pdf(config)
        today = datetime.now()
        digits = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
        day, year = str(today.day).translate(digits), str(today.year).translate(digits)
        config.html_last_updated_fmt = day + " %b " + year
    translate_pdf_cover(config)


def setup(app):
    app.connect("config-inited", translate_html_title)



# -- Options for LaTeX output ---------------------------------------------

latex_elements = {
    # The paper size ('letterpaper' or 'a4paper').
    "papersize": "a4paper",
    "fncychap": "\\usepackage{fncychap}",
    "fontpkg": "\\usepackage[default]{lato}\\usepackage[T1]{fontenc}",
    "figure_align": "htbp",
    # The font size ('10pt', '11pt' or '12pt').
    #
    "pointsize": "12pt",
    "extraclassoptions": "oneside",
    # The font size ('10pt', '11pt' or '12pt').
    #'pointsize': '10pt',
    # Additional stuff for the LaTeX preamble.
    "preamble": r"""
        %%% FRONTMATTER %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
        %
        %%%add number to subsubsection 2=subsection, 3=subsubsection
        \setcounter{secnumdepth}{3}
        %
        %%%% Table of content upto 2=subsection, 3=subsubsection
        \setcounter{tocdepth}{2}
        %\usepackage{amsmath,amsfonts,amssymb,amsthm}   % not needed since we don't math
        %\usepackage{graphicx}                          % not needed here because imported in sphinx.sty
        %
        %%% reduce spaces for Table of contents, figures and tables
        %%% it is used "\addtocontents{toc}{\vskip -1.2cm}" etc. in the document
        \usepackage[notlot,nottoc,notlof]{}

        % \usepackage{color}                            % not needed here because imported in sphinx.sty
        % \usepackage{transparent}
        % \usepackage{eso-pic}
        % \usepackage{lipsum}

        %% spacing between line
        \usepackage{setspace}
        \onehalfspacing
        % \doublespacing
        % \singlespacing

        %%% datetime
        \usepackage{datetime}
        \newdateformat{MonthYearFormat}{\monthname[\THEMONTH], \THEYEAR}



        %%% HEADERS TEXT %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
        \usepackage{fancyhdr}
        % plain = first-page of each chapter
        \fancypagestyle{plain}{
            \fancyhf{}
            \fancyhead{}
            \renewcommand{\headrulewidth}{0pt}
            \renewcommand{\footrulewidth}{0pt}
            \fancyfoot[C]{{\small\thepage}}
        }
        % normal = subclass of plain = applies to rest of pages
        \fancypagestyle{normal}{
            \fancyhead{}
            \fancyhead[L]{\small\rightmark}
            \fancyhead[R]{{\small\thepage}}
            \renewcommand{\headrulewidth}{0.4pt}
            \renewcommand{\footrulewidth}{0pt}
            \fancyfoot[C]{{}}  % undo the \fancyfoot[C]{{\small\thepage}} in the base class
            %   \fancyfoot[R]{\ifthenelse{\isodd{\value{page}}}{{\tiny Learning Equality} }{\href{https://learningequality.org}{\tiny learningequality.org}}}
            %%% Alternating Footer for two side
            %%% \fancyfoot[RO, RE]{\scriptsize Learning Equality (info@learningequality.org)}
        }
        %% callback that changes document header text
        %%                                               = section number counter (\thesection)
        %%                                                          + the section title
        \renewcommand{\sectionmark}[1]{\markboth{}{\emph{\thesection~#1}}}
        %%%% optional: uncomment next line to change header on every \section and not on \subsection
        %%%% \renewcommand{\subsectionmark}[1]{}


        %%reduce spacing for itemize ???
        \usepackage{enumitem}
        \setlist{nosep}

        %%%%%%%%%%% Quote Styles at the top of chapter ???
        \usepackage{epigraph}
        \setlength{\epigraphwidth}{0.8\columnwidth}
        \newcommand{\chapterquote}[2]{\epigraphhead[60]{\epigraph{\textit{#1}}{\textbf {\textit{--#2}}}}}
        %%%%%%%%%%% Quote for all places except Chapter
        \newcommand{\sectionquote}[2]{{\quote{\textit{``#1''}}{\textbf {\textit{--#2}}}}}

    """,
    "maketitle": r"""

        %%% SET PDF INFO %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
        % Note: this has to be after preamble where \title and \author are defined
        \makeatletter
        \hypersetup{
            pdftitle=\@title,
            pdfauthor=\@author,
            pdfkeywords={Kolibri, Kolibri Studio, offline learning, open educational resources},
            pdfsubject={Kolibri},
            pdfstartview=Fit,   % default value
            pdfstartpage=1,     % default value
            % other available options:
            % pdfstartview={FitH},
            % pdfpagelayout=SinglePage,
            % pdfpagelabels=true,
            % bookmarksopen=true,
            % bookmarksopenlevel=0
        }
        \makeatother

        %%%  COVER PAGE  %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
        \pagenumbering{Roman} %%% to avoid page 1 conflict with actual page 1

        \begin{titlepage}
            \centering
            \vspace*{20mm} %%% * is used to give space from top

            \begin{figure}[!h]
            \centering
            \includegraphics[width=0.95\textwidth]{kolibri-contexts.pdf}
            \end{figure}

            \vspace{0mm}
            \textbf{\Huge {@TITLE@}}

            \vspace{0mm}
            \small @PUBLISHER@

            %% \vfill adds at the bottom
            \vfill
            \small \textit{@MORE_INFO@}

            \medskip
            {\footnotesize @REVIEW_NOTICE@\par}
        \end{titlepage}

        \clearpage
        \pagenumbering{roman}
        \tableofcontents
        % \listoffigures
        % \listoftables
        \clearpage
        \pagenumbering{arabic}
        """,
    # Latex figure (float) alignment
    # 'figure_align': 'htbp',
    #
    # GLOBAL OPTIONS FOR THE sphynx.sty STYLE CLASS ############################
    "sphinxsetup": r"""
        hmargin={1in,1in}, vmargin={1.2in,0.7in},
        TitleColor={rgb}{0,0,0},
        InnerLinkColor={rgb}{0,0,1},
        OuterLinkColor={rgb}{0,0,1},
        verbatimwithframe=false,
        VerbatimColor={rgb}{0.95,0.95,0.95},
        verbatimvisiblespace={},
        verbatimcontinued={}""",
    "tableofcontents": " ",
}


# Show URLs in footnote
latex_show_urls = "footnote"

# Grouping the document tree into LaTeX files. List of tuples:
latex_documents = [
    (
        "index",  # source start file,
        "kolibri.tex",  # target name,
        u"Kolibri User Guide",  # title,
        u"Published by learningequality.org",  # author,
        "manual",  # documentclass [howto, manual, or own class])
    ),
]

# The name of an image file (relative to this directory) to place at the top of
# the title page.
# latex_logo = None
latex_logo = "kolibri-contexts.pdf"

# For "manual" documents, if this is true, then toplevel headings are parts,
# not chapters.
# latex_use_parts = False

# If true, show page references after internal links.
# latex_show_pagerefs = False

# If true, show URL addresses after external links.
# latex_show_urls = False

# Documents to append as an appendix to all manuals.
# latex_appendices = []

# If false, no module index is generated.
# latex_domain_indices = True