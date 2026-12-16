import re,subprocess,hashlib
from pathlib import Path
src=Path('sample.md').read_text()
rev=hashlib.sha256(src.encode()).hexdigest()[:10]
toc=body=''
ids=set()
for page,s in enumerate(src.split('# ')[1:],1):
    title,*blocks=s.strip().split('\n\n@')
    toc+=f'<a href="#p{page}">{title}</a>'
    body+=f'<section id="p{page}"><small>テンソル幾何入門　 I　　 /　　 試読版　　{page:02}　</small><h2>{title}</h2>'
    for b in blocks:
        key,md=b.split('\n',1)
        detail=key.startswith('!')
        key=key.lstrip('!')
        assert key not in ids
        ids.add(key)
        html=subprocess.check_output(['pandoc','-f','markdown','-t','html5','--mathml','--wrap=none'],input=md,text=True)
        if detail: html='<details><summary>解答を読む</summary>'+html+'</details>'
        body+=f'<div id="{key}" class="block"><button class="add" aria-label="この箇所に注釈">＋</button><div class="copy">{html}</div></div>'
    body+='</section>'
out=Path('reader.html').read_text().replace('@@REV',rev).replace('@@BODY',body).replace('@@TOC',toc)
Path('Tensor.html').write_text(out)
if __name__=='__main__' and '--pdf' in __import__('sys').argv:
    tex=r"""\documentclass[10pt]{article}
\usepackage[a5paper,left=15mm,right=15mm,top=16mm,bottom=17mm]{geometry}
\usepackage{amsmath,amssymb,fontspec,xcolor}
\setmainfont{Noto Serif CJK JP}
\XeTeXlinebreaklocale "ja"
\XeTeXlinebreakskip=0pt plus 1pt
\definecolor{ink}{HTML}{183B40}
\definecolor{red}{HTML}{A14228}
\setlength{\parindent}{0pt}
\setlength{\parskip}{7pt}
\pagestyle{empty}
\begin{document}\color{ink}\baselineskip=17pt
"""
    for page,s in enumerate(src.split('# ')[1:],1):
        title,*blocks=s.strip().split('\n\n@')
        if page>1: tex+='\\newpage\n'
        tex+=r'{\small\color{red} テンソル幾何入門　I　　／　　試読版　　'+str(page)+r'}\par{\Large\bfseries '+title+r'}\par\medskip'+'\n'
        for b in blocks:
            key,md=b.split('\n',1)
            md=re.sub(r'\[([^\]]+)\]\(#[a-z]+\)',r'\1',md)
            md=re.sub(r'\*\*(.*?)\*\*',r'\\textbf{\1}',md)
            md=re.sub(r'\$\$(.*?)\$\$',r'\\[\1\\]',md,flags=re.S)
            tex+=('\\textbf{解答}　' if key.startswith('!') else '')+md.replace('□',r'$\square$')+'\n\n'
    Path('Tensor.tex').write_text(tex+r'\end{document}')
    subprocess.run(['xelatex','-halt-on-error','-interaction=nonstopmode','Tensor.tex'],check=True)
