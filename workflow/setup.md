# Set up HowTheFrogbotWorks

Use the **first project.zip returned by the scoping chat**. The book already includes hugo.toml, content, layouts, figures and the workflow. The following commands assume macOS, Git, Make, Python 3.11+ and Hugo 0.158+.

## 1. Unpack once

Start in the directory where you keep your projects. If you have already extracted the ZIP, change into the directory containing the Makefile and skip this block.

```sh
mkdir HowTheFrogbotWorks &&
  cd HowTheFrogbotWorks &&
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
git commit -m "Start HowTheFrogbotWorks"
make serve
```

Open <http://localhost:8888/>. Check the contents and follow a chapter link. Press Control-C to stop the server.

## 3. Connect GitHub when ready

Create an empty repository first. Confirm the owner and repository name below before publishing. Skip this block if you want to keep the book local.

```sh
git remote add origin https://github.com/Jason2Brownlee/HowTheFrogbotWorks.git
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
