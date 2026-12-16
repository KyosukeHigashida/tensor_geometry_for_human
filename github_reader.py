"""Render the six trial sections as native GitHub Markdown."""
from pathlib import Path
import re
from hashlib import sha256
from urllib.parse import urlencode

source = Path('sample.md').read_text()
rev = sha256(source.encode()).hexdigest()[:10]
parts = source.split('# ')[1:]
url = 'https://github.com/KyosukeHigashida/tensor_geometry_for_human/issues/new?'
output = ['# テンソル幾何入門 I　試読版', 'テンソルの変換可能性から距離空間へ',
          '第1・5・6章から二節ずつを収めました。各節末の「この節について質問・修正依頼を書く」を押すと、原稿の版と節番号を記入した下書きが開きます。送信するまで投稿されません。']
output.append('\n'.join(f'- [{s.splitlines()[0]}](#s{i})' for i,s in enumerate(parts,1)))
for i,part in enumerate(parts,1):
    title,*blocks = part.strip().split('\n\n@')
    output.extend([f'<a name="s{i}"></a>',f'## {title}'])
    for block in blocks:
        key,text = block.split('\n',1)
        anchor = key.lstrip('!')
        output.append(f'<a name="{anchor}"></a>')
        text = re.sub(r'\$\$(.*?)\$\$',lambda m:'\n\n```math\n'+m[1]+'\n```\n\n',text,flags=re.S)
        if key.startswith('!'):
            text = '<details>\n<summary>解答を読む</summary>\n\n'+text+'\n\n</details>'
        output.append(text.strip())
    link = url+urlencode({'title':f'【試読】{title}', 'body':f'sample.md / {rev} / {title}\n\n該当箇所\n\n> \n\n質問・修正依頼\n\n'})
    output.extend([f'[この節について質問・修正依頼を書く]({link})　・　[目次へ](#contents)','---'])
output.insert(0,'<a name="contents"></a>')
output.append(f'原稿版 `{rev}`　／　[参考文献と構成案](GUIDE.md)')
Path('READ.md').write_text('\n\n'.join(output)+'\n')
