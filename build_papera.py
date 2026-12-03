#!/usr/bin/env python3
"""Build paperk.tex (LaTeX article, the look of Papers L and M) from the paper's markdown.

Adapted from AFM/PaperM/build_paperm.py, which is the pipeline behind Paper M: same preamble
(Latin Modern, 11 pt, 1 in margins, theorem environments, the linked \\src macro), same
post-processing. The markdown stays the working source; paperk.tex is the typeset artifact
of record.

Pipeline: paper --(strip title/provenance, split abstract)--> pandoc -t latex --> post-process
(heading levels/numbers, `File.lean:NN` -> linked \\src, module names -> repo links,
Unicode -> math outside code, tables, verbatim) --> paperk.tex --> xelatex twice.

Usage: python3 build_paperk.py [SOURCE.md] [OUT.tex]
"""
import os
import re
import subprocess
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else 'PAPER.md'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'papera.tex'
TREE = 'lean'

PREAMBLE = r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\setsansfont{Latin Modern Sans}
\setmonofont{DejaVu Sans Mono}[Scale=0.86]
\usepackage{xcolor}
\usepackage{booktabs}
\usepackage{array}
\usepackage{calc}
\usepackage{longtable}
\usepackage{seqsplit}
\usepackage{fancyvrb}
\usepackage{fvextra}
\fvset{breaklines=true,breakanywhere=true,fontsize=\small}
\usepackage[hidelinks]{hyperref}
\usepackage{url}

\providecommand{\textquotesingle}{'}
\providecommand{\textquotedbl}{"}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}

\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}

% A declaration of the development; the anchors resolve against the pinned tree.
\urlstyle{tt}
\newcommand{\src}[2]{\texttt{#1}:#2}

\title{Two-intersection sets of odd square order\\[2pt]
\large affine constructions, classifications, and a Lean 4 cyclic reformulation}
\author{Josh Bald\\ \small Independent researcher, Ontario, Canada\\ \small\texttt{jpbald93@gmail.com}\\
\small ORCID: \texttt{0009-0002-1317-6489}
\thanks{\copyright~2026 Josh Bald. Licensed under CC BY 4.0
(\url{https://creativecommons.org/licenses/by/4.0/}). The accompanying Lean code is licensed under
the Apache License 2.0.}}
\date{3 December 2026}
\emergencystretch=3em
\begin{document}
\sloppy
\maketitle

"""

UNICODE = [
    # set letters
    ('ℂ', r'$\mathbb{C}$'), ('ℕ', r'$\mathbb{N}$'), ('ℚ', r'$\mathbb{Q}$'), ('ℝ', r'$\mathbb{R}$'),
    ('ℙ', r'$\mathbb{P}$'), ('ℤ', r'$\mathbb{Z}$'),
    # arrows and relations
    ('⇄', r'$\rightleftarrows$'), ('↔', r'$\leftrightarrow$'), ('⇒', r'$\Rightarrow$'),
    ('→', r'$\to$'), ('←', r'$\leftarrow$'), ('↑', r'$\uparrow$'), ('↦', r'$\mapsto$'),
    ('⟶', r'$\longrightarrow$'), ('⇔', r'$\Leftrightarrow$'),
    ('⊤', r'$\top$'), ('⊥', r'$\bot$'), ('⊆', r'$\subseteq$'), ('⊂', r'$\subset$'),
    ('⊇', r'$\supseteq$'), ('⊃', r'$\supset$'), ('∪', r'$\cup$'), ('∩', r'$\cap$'),
    ('⊔', r'$\sqcup$'), ('⊓', r'$\sqcap$'), ('∅', r'$\varnothing$'),
    ('∀', r'$\forall$'), ('∃', r'$\exists$'), ('∧', r'$\land$'), ('∨', r'$\lor$'),
    ('¬', r'$\neg$'), ('∈', r'$\in$'), ('∉', r'$\notin$'),
    ('≤', r'$\le$'), ('≥', r'$\ge$'), ('≠', r'$\ne$'), ('≡', r'$\equiv$'),
    ('≈', r'$\approx$'), ('∼', r'$\sim$'), ('≃', r'$\simeq$'), ('≅', r'$\cong$'),
    ('≔', r'$:=$'), ('∝', r'$\propto$'),
    # operators and delimiters
    ('∘', r'$\circ$'), ('·', r'$\cdot$'), ('•', r'$\bullet$'), ('−', r'$-$'),
    ('×', r'$\times$'), ('∞', r'$\infty$'), ('⊗', r'$\otimes$'), ('⊕', r'$\oplus$'),
    ('⊙', r'$\odot$'), ('∑', r'$\sum$'), ('∏', r'$\prod$'), ('∫', r'$\int$'),
    ('⟨', r'$\langle$'), ('⟩', r'$\rangle$'), ('‖', r'$\|$'), ('√', r'$\surd$'),
    ('⌊', r'$\lfloor$'), ('⌋', r'$\rfloor$'), ('⌈', r'$\lceil$'), ('⌉', r'$\rceil$'),
    ('⋯', r'$\cdots$'), ('⋮', r'$\vdots$'),
    # Greek, lower case
    ('α', r'$\alpha$'), ('β', r'$\beta$'), ('γ', r'$\gamma$'), ('δ', r'$\delta$'),
    ('ε', r'$\varepsilon$'), ('ζ', r'$\zeta$'), ('η', r'$\eta$'), ('θ', r'$\theta$'),
    ('ι', r'$\iota$'), ('κ', r'$\kappa$'), ('λ', r'$\lambda$'), ('μ', r'$\mu$'),
    ('ν', r'$\nu$'), ('ξ', r'$\xi$'), ('π', r'$\pi$'), ('ρ', r'$\rho$'),
    ('σ', r'$\sigma$'), ('τ', r'$\tau$'), ('υ', r'$\upsilon$'), ('φ', r'$\varphi$'),
    ('χ', r'$\chi$'), ('ψ', r'$\psi$'), ('ω', r'$\omega$'),
    # Greek, upper case
    ('Γ', r'$\Gamma$'), ('Δ', r'$\Delta$'), ('Θ', r'$\Theta$'), ('Λ', r'$\Lambda$'),
    ('Ξ', r'$\Xi$'), ('Π', r'$\Pi$'), ('Σ', r'$\Sigma$'), ('Φ', r'$\Phi$'),
    ('Ψ', r'$\Psi$'), ('Ω', r'$\Omega$'),
    # digits and marks
    ('⁰', r'$^0$'), ('¹', r'$^1$'), ('²', r'$^2$'), ('³', r'$^3$'), ('⁴', r'$^4$'),
    ('₀', r'$_0$'), ('₁', r'$_1$'), ('₂', r'$_2$'), ('₃', r'$_3$'), ('₄', r'$_4$'),
    ('₅', r'$_5$'), ('₆', r'$_6$'), ('₇', r'$_7$'), ('₈', r'$_8$'), ('₉', r'$_9$'),
    ('ᵢ', r'$_i$'), ('ⱼ', r'$_j$'), ('′', r"$'$"), ('″', r"$''$"),
    ('—', '---'), ('–', '--'), ('…', r'\ldots{}'), ('§', r'\S{}'),
    ('ℓ', r'$\ell$'), ('𝔭', r'$\mathfrak{p}$'), ('ı', r'\i{}'),
    ('∓', r'$\mp$'), ('∤', r'$\nmid$'), ('⁺', r'$^{+}$'),
]


def module_exists(name):
    """True when `name` (or TwoInt/<name>) is a module in the paper's Lean tree."""
    return (os.path.exists(os.path.join(TREE, name))
            or os.path.exists(os.path.join(TREE, 'TwoInt', name)))


SUB = {'₀':'0','₁':'1','₂':'2','₃':'3','₄':'4','₅':'5','₆':'6','₇':'7','₈':'8','₉':'9',
       'ᵢ':'i','ⱼ':'j','ₙ':'n','ₖ':'k','ᵣ':'r'}
OPS = [('Σ', r'\sum'), ('∑', r'\sum'), ('⊗', r'\otimes'), ('·', r'\cdot'), ('∈', r'\in'),
       ('≤', r'\le'), ('≥', r'\ge'), ('≠', r'\ne'), ('→', r'\to'), ('⇒', r'\Rightarrow'),
       ('Π', r'\Pi'), ('Σ', r'\sum'), ('σ', r'\sigma'), ('ρ', r'\rho'), ('κ', r'\kappa'),
       ('ℂ', r'\mathbb{C}'), ('−', '-'), ('⌊', r'\lfloor'), ('⌋', r'\rfloor'),
       ('…', r'\ldots'), ('′', "'"), ('|', '|'), ('⟨', r'\langle'), ('⟩', r'\rangle')]


def formula_line(text):
    """Unicode formula -> LaTeX math for a single-line display (no Lean in it)."""
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch in SUB:
            # a run of subscripts after a symbol becomes a TeX subscript
            run = ''
            while i < len(text) and text[i] in SUB:
                run += SUB[text[i]]
                i += 1
            out.append('_{' + run + '}')
            continue
        rep = dict(OPS).get(ch)
        if not rep:
            out.append(ch)
        elif rep.startswith('\\') and rep[-1].isalpha():
            out.append(rep + ' ')          # a control word must not glue to the next token
        else:
            out.append(rep)
        i += 1
    body = ''.join(out)
    # `\sum_{i=1}^{r}` written as `\sum_{i=1}^{r}` is already TeX; braces of the source stay literal
    return body


LEAN_WORDS = re.compile(r'\b(KRank|IsType|EssentiallyEqual|triple|def|theorem|lemma|simp|by|'
                        r'fun|Prop|Type|Gen|Core)\b')


def is_formula_span(inner):
    if len(inner) > 70 or ' : ' in inner or ':=' in inner or '_' in inner:
        return False
    if not re.search(r'[⊗Σ·≤≥−→⌊⌋|]', inner):
        return False
    if LEAN_WORDS.search(inner):
        return False
    if re.search(r'[A-Za-z]{5,}', inner.replace('col', '').replace('max', '')):
        return False
    return True


def mathsify(text):
    """A bare fenced block that is one line of a display formula becomes a display equation."""
    def repl(m):
        block = m.group(1).strip('\n')
        if ('\n' in block or not re.search(r'[Σ⊗]', block)
                or re.search(r'\b(def|theorem|lemma|instance|structure|fun|by|:=|∃|∀)\b', block)):
            return m.group(0)
        return '\n$$\n' + formula_line(block).strip() + '\n$$\n'
    return re.sub(r'```\n(.*?)```', repl, text, flags=re.S)


def mathsify_spans(text):
    """A backticked expression in running text (`M1(:,i) x M2(:,i)`) is math, not code."""
    def repl(m):
        inner = m.group(1)
        if not is_formula_span(inner):
            return m.group(0)
        tex = formula_line(inner).strip()
        tex = re.sub(r'\bmax\b', r'\\max', tex)
        tex = re.sub(r'\bcol\b', r'\\mathrm{col}', tex)
        return '$' + tex + '$'
    return re.sub('`([^`\n]+)`', repl, text)


def strip_source(text):
    text = re.sub(r'\A# .*?\n', '', text, count=1)
    # the final-version block names commits and checks, not mathematics: it lives on the title page
    text = re.sub(r'\n\*Final version,[^*]*\*\n', '\n', text, count=1)
    text = re.sub(r'\n\*Draft v[^*]*\*\n', '\n', text, count=1)
    m = re.search(r'\n## Abstract\n\n(.*?)\n\n(?=## )', text, flags=re.S)
    abstract = m.group(1) if m else None
    if m:
        text = text[:m.start()] + text[m.end():]
    return text, abstract


def convert(text):
    body = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'latex', '--wrap=preserve',
                           '--no-highlight'], input=text, capture_output=True, text=True,
                          check=True).stdout
    body = body.replace('\\subsubsection{', '\\PAPERKSUB{')
    body = body.replace('\\subsection{', '\\section{')
    body = body.replace('\\PAPERKSUB{', '\\subsection{')
    body = re.sub(r'\\(section|subsection)\{(\d+(?:\.\d+)?)[. ]+\s*', r'\\\1{', body)
    body = body.replace('\\section{References}', '\\section*{References}')
    body = body.replace('\\begin{center}\\rule{0.5\\linewidth}{0.5pt}\\end{center}\n', '')
    body = body.replace('\\textasciitilde{}', '\\textasciitilde')
    body = body.replace('\\begin{verbatim}', '\\begin{Verbatim}')
    body = body.replace('\\end{verbatim}', '\\end{Verbatim}')
    body = body.replace('\\begin{longtable}', '{\\scriptsize\\begin{longtable}')
    body = body.replace('\\end{longtable}', '\\end{longtable}}')

    # `Kruskal/Bridge.lean:22` and bare `IndexSetCasePos.lean:66` -> linked \src at the pin
    def anchor(m):
        path, ln = m.group(1), m.group(2)
        if '/' not in path:
            path = ('TwoInt/' + path) if module_exists('TwoInt/' + path) else path
        return r'\src{' + path + '}{' + ln + '}'
    body = re.sub(r'\\texttt\{([A-Za-z0-9_][A-Za-z0-9_./-]*\.lean)\s*:\s*(\d+)(?:,\s*\d+)*\}', anchor, body)

    # a backticked module name without a line -> a link into the pinned tree
    def link_module(m):
        # no public repository yet: keep the module name as plain typewriter text
        return m.group(0)
    body = re.sub(r'\\texttt\{([A-Za-z0-9_][A-Za-z0-9_./-]*\.lean)\}', link_module, body)

    def chunk_hash(m):
        h = m.group(1)
        return '\\texttt{' + '\\allowbreak '.join(h[i:i + 8] for i in range(0, len(h), 8)) + '}'
    body = re.sub(r'\\texttt\{([0-9a-f]{64})\}', chunk_hash, body)
    return body


def breakable_texttt(text):
    def repl(m):
        inner = m.group(1)
        # only long paths, module names and hashes need breaking; a formula span must stay as typed
        if ('\\seqsplit' in inner or '\\allowbreak' in inner
                or not re.search(r'/|\.lean|[0-9a-f]{32,}', inner)):
            return m.group(0)
        inner = inner.replace('\\_', '\\_\\allowbreak ').replace('.', '.\\allowbreak ')
        inner = inner.replace('/', '/\\allowbreak ').replace(':', '\\allowbreak :')
        return '\\texttt{' + inner + '}'
    return re.sub(r'\\texttt\{([^{}]*)\}', repl, text)


SUP = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')


def sup_runs(text):
    """Superscript runs (10⁻⁴, 3⁸) become one math span each."""
    text = re.sub(r'⁻([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '$^{-%s}$' % m.group(1).translate(SUP), text)
    return re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '$^{%s}$' % m.group(1).translate(SUP), text)


def latexify_unicode(text):
    parts = re.split(r'(\\begin\{Verbatim\}.*?\\end\{Verbatim\}|\\\[.*?\\\]|\\\(.*?\\\)'
                     r'|\$[^$]*\$|\\texttt\{[^{}]*\})', text, flags=re.S)
    out = []
    for part in parts:
        if (part.startswith('\\begin{Verbatim}') or part.startswith('\\texttt{')
                or part.startswith('\\[') or part.startswith('\\(')
                or (part.startswith('$') and part.endswith('$'))):
            out.append(part)
            continue
        part = sup_runs(part)
        for ch, rep in UNICODE:
            part = part.replace(ch, rep)
        out.append(part)
    return ''.join(out)


def main():
    raw = open(SRC, encoding='utf-8').read()
    raw = mathsify_spans(mathsify(raw))
    text, abstract = strip_source(raw)
    body = latexify_unicode(breakable_texttt(convert(text)))
    abstract_tex = ''
    if abstract:
        abstract_tex = latexify_unicode(breakable_texttt(convert(abstract))).strip()
    head = PREAMBLE
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(head)
        if abstract_tex:
            f.write('\\begin{abstract}\n' + abstract_tex + '\n\\end{abstract}\n\n')
        f.write(body)
        f.write('\n\\end{document}\n')
    print(f'wrote {OUT}')


if __name__ == '__main__':
    main()
