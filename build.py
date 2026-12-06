import markdown,os,shutil,re,glob
css="""body{max-width:760px;margin:2em auto;padding:0 1em;font:17px/1.6 Georgia,serif;color:#222;background:#fbf8f1}
h1,h2{font-weight:normal}img{max-width:100%;border:1px solid #ddd}blockquote{border-left:3px solid #8b2500;margin-left:0;padding-left:1em;color:#444}
a{color:#8b2500}code{font-size:90%}nav{font-size:90%;margin-bottom:2em}"""
os.makedirs('docs/plates',exist_ok=True)
for f in glob.glob('plates/*.png')+glob.glob('plates/*.jpg'): shutil.copy(f,'docs/plates/')
open('docs/style.css','w').write(css)
items=[]
for f in sorted(glob.glob('lectures/*.md')):
    src=open(f).read(); slug=os.path.basename(f)[3:-3]
    title=src.splitlines()[0].lstrip('# ')
    html=markdown.markdown(src.replace('../plates/','../plates/'),extensions=['extra'])
    os.makedirs(f'docs/{slug}',exist_ok=True)
    open(f'docs/{slug}/index.html','w').write(f'<!doctype html><meta charset=utf-8><title>{title}</title><link rel=stylesheet href=../style.css><nav><a href=../>Three Lectures in Answer to Aristotle</a></nav>{html}')
    items.append((slug,title))
idx=markdown.markdown(open('README.md').read(),extensions=['extra'])
open('docs/index.html','w').write('<!doctype html><meta charset=utf-8><title>Three Lectures in Answer to Aristotle</title><link rel=stylesheet href=style.css>'+idx)
open('docs/.nojekyll','w').write('')
