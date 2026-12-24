"""The bundled Hugo files, first-run instructions and isolated rendering test."""
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

REQUIRED = ('all.html', '_partials/styles.html',
            '_partials/docs/inject/head.html',
            '_partials/docs/inject/content-before.html',
            '_shortcodes/chapter-toc.html',
            '_markup/render-passthrough.html',
            '_markup/render-image.html', '_markup/render-link.html')
SHORTCODE = '{{< chapter-toc >}}'


def check_templates():
    missing = [f for f in REQUIRED if not (Path('layouts') / f).is_file()]
    if missing:
        raise ValueError('Use the local project or make zip-full. Missing layouts: '
                         + ', '.join(missing))
    if Path('content/_index.md').read_text().count(SHORTCODE) != 1:
        raise ValueError('Keep one '+SHORTCODE+' on the book home page.')
    config = tomllib.loads(Path('hugo.toml').read_text())
    goldmark = config.get('markup',{}).get('goldmark',{})
    math = goldmark.get('extensions',{}).get('passthrough',{})
    delimiters = math.get('delimiters',{})
    if (not math.get('enable') or ['$','$'] not in delimiters.get('inline',[])
            or ['$$','$$'] not in delimiters.get('block',[])):
        raise ValueError('Restore the inline and display math settings in hugo.toml.')
    if config.get('layoutDir','layouts') != 'layouts':
        raise ValueError('The bundled site uses the root layouts directory.')


def setup(brief, book):
    """Keep the initial commands copyable and independent of machine-specific paths."""
    project = brief.get('project','')
    if not re.fullmatch('[A-Za-z][A-Za-z0-9_-]*',project):
        project = 'MyBook'
    repo = book.get('repository','').rstrip('/')
    if not re.fullmatch(r'https://github\.com/[A-Za-z0-9-]+/[A-Za-z0-9_.-]+', repo):
        repo = 'https://github.com/Jason2Brownlee/'+project
    repo = repo.removesuffix('.git')
    return f'''# Set up {project}

Use the **first project.zip returned by the scoping chat**. The book already includes hugo.toml, content, layouts, figures and the workflow. The following commands assume macOS, Git, Make, Python 3.11+ and Hugo 0.158+.

## 1. Unpack once

Start in the directory where you keep your projects. If you have already extracted the ZIP, change into the directory containing the Makefile and skip this block.

```sh
mkdir {project} &&
  cd {project} &&
  unzip -q "$HOME/Downloads/project.zip"
```

## 2. Initialize Git and check the site

```sh
git init -b main
make check
make test-site
make site
git add .gitignore Makefile README.md hugo.toml content layouts static workflow
git diff --cached --stat
```

Check the staged list. The generated build directory stays out of Git. The site test checks math, headings and contents using a temporary example. The site build renders your actual book.

```sh
git commit -m "Start {project}"
make serve
```

Open <http://localhost:8889/>. Check the contents and follow a chapter link. Press Control-C to stop the server.

## 3. Connect GitHub when ready

Create an empty repository first. Confirm the owner and repository name below before publishing. Skip this block if you want to keep the book local.

```sh
git remote add origin {repo}.git
git remote -v
git push -u origin main
```

## 4. Start the next chat

```sh
make zip
make next
make prompt | pbcopy
```

Attach **build/project.zip** and anything listed by the prompt. Leave your local layouts in place. For a separate site review, run **make zip-full** and attach **build/project_full.zip**.

## About Hugo’s force flag

The ZIP supplies the site. Skip scaffolding in the extracted book. If you prefer to create Hugo’s stock directories in an existing nonempty directory, use `hugo new project . --force` there **before** unpacking any book files. Older Hugo releases use `hugo new site . --force`. Keep the book’s version of hugo.toml and its layouts. See the [Hugo command reference](https://gohugo.io/commands/hugo_new_project/).
'''


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.headings = []
        self.in_title = False
        self.toc_depth = self.tocs = self.math = self.styles = self.displays = 0
        self.links = []
        self.in_head = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        classes = props.get('class','').split()
        if tag == 'head':
            self.in_head = True
        if tag == 'h1':
            self.in_title = True
            self.headings.append('')
        if tag == 'math':
            self.math += 1
        if 'katex-display' in classes:
            self.displays += 1
        if tag == 'link' and self.in_head and 'katex.min.css' in props.get('href',''):
            self.styles += 1
        if tag == 'div':
            if self.toc_depth:
                self.toc_depth += 1
            elif 'chapter-toc' in classes:
                self.tocs += 1
                self.toc_depth = 1
        if self.toc_depth and tag == 'a':
            self.links.append(urlsplit(props['href']).path)

    def handle_data(self, data):
        if self.in_title:
            self.headings[-1] += data

    def handle_endtag(self, tag):
        if tag == 'head':
            self.in_head = False
        if tag == 'h1':
            self.in_title = False
        if tag == 'div' and self.toc_depth:
            self.toc_depth -= 1


def verify(site):
    cases = [('', 'Test book'), ('docs', 'Synopsis'),
             ('docs/z-first', 'First chapter'), ('docs/a-second', 'Second chapter')]
    for route,title in cases:
        path = site / route / 'index.html'
        page = Page(path.read_text(encoding='utf8'))
        if [h.strip() for h in page.headings] != [title]:
            raise ValueError(f'{route or "Home"} should have one H1 from its title.')
        if not route:
            if page.tocs != 1 or page.links != ['/docs/z-first/', '/docs/a-second/']:
                raise ValueError('The home page needs one contents list in weight order.')
        if route == 'docs/z-first':
            if (page.math,page.displays,page.styles) != (2,1,1):
                raise ValueError('Expected two equations, one display and one KaTeX stylesheet.')
        elif page.math or page.styles:
            raise ValueError(f'Unexpected math or KaTeX stylesheet on {route or "home"}.')


def smoke(hugo):
    check_templates()
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        shutil.copytree('layouts',root/'layouts')
        shutil.copyfile('hugo.toml',root/'hugo.toml')
        (root/'content/docs').mkdir(parents=True)
        def page(rel,title,weight,body):
            (root/'content'/rel).write_text(
                f'---\ntitle: "{title}"\nweight: {weight}\n---\n\n{body}\n', encoding='utf8')
        page('_index.md','Test book',1,SHORTCODE)
        page('docs/_index.md','Synopsis',2,'[First chapter](z-first.md)')
        page('docs/z-first.md','First chapter',10,'Inline $a+b$.\n\n$$\na+b=c\n$$')
        page('docs/a-second.md','Second chapter',20,'A page without equations.')
        subprocess.run([hugo,'--quiet','--baseURL','https://example.org/'],
                       cwd=root,check=True)
        verify(root/'public')


if __name__ == '__main__':
    try:
        if sys.argv[1] == 'test':
            smoke(shutil.which(sys.argv[2]) or sys.argv[2])
        else:
            check_templates()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f'Hugo check failed. {error}')
