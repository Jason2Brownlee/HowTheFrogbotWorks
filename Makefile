# Run from the repository root. Commands are quiet unless a check fails.
.DEFAULT_GOAL := help
.DELETE_ON_ERROR:
PYTHON ?= python3
HUGO ?= hugo
PANDOC ?= pandoc
INKSCAPE ?= inkscape
LATEXMK ?= latexmk
EPUBCHECK ?= epubcheck
PORT ?= 8889
UPDATE ?= $(HOME)/Downloads/update.zip
BUILD := build
PUB := workflow/publication
TOOLS := workflow/tools
FLOW := $(PYTHON) $(TOOLS)/flow.py
BOOK := $(PYTHON) $(PUB)/book.py
MODEL := $(PYTHON) workflow/models/manage.py
MS := $(BUILD)/manuscript.md
PDF := $(BUILD)/manuscript.pdf
EPUB := $(BUILD)/ebook.epub
PRINT := $(BUILD)/paperback.pdf
TEX := $(BUILD)/manuscript.tex
TAG = $(shell $(PYTHON) $(PUB)/book.py version)
FLAGS := --fail-if-warnings \
         --metadata-file=$(BUILD)/metadata.yaml \
         --lua-filter=$(PUB)/layout.lua

.PHONY: help next prompt zip apply inspect check test refresh begin begin-extra
.PHONY: setup zip-full test-site check-layouts
.PHONY: finish site serve manuscript pdf epub paperback books epubcheck
.PHONY: test-model reproduce compare record figures downloads tag push-tag

help:
	@cat workflow/commands.txt

setup:
	@cat workflow/setup.md

next:
	@cat workflow/next.md

prompt:
	@sed -n '/^```text$$/,/^```$$/{/^```/!p;}' workflow/next.md

zip:
	@$(FLOW) zip

zip-full:
	@$(FLOW) zip-full

apply:
	@$(FLOW) apply "$(UPDATE)"

inspect:
	@$(FLOW) inspect "$(UPDATE)"

check:
	@$(FLOW) check
	@$(BOOK) check

test:
	@$(PYTHON) $(TOOLS)/test_pack.py

refresh:
	@$(FLOW) refresh

begin:
	@$(FLOW) begin

begin-extra:
	@$(FLOW) begin-extra

finish:
	@$(FLOW) finish

check-layouts:
	@$(PYTHON) $(TOOLS)/web.py check

test-site:
	@$(PYTHON) $(TOOLS)/web.py test "$(HUGO)"

site: check-layouts
	@"$(HUGO)" --quiet --destination $(BUILD)/site

serve: check-layouts
	@"$(HUGO)" server --quiet --disableFastRender \
		--baseURL "http://localhost:$(PORT)/" \
		--port $(PORT)

test-model:
	@$(MODEL) test

reproduce: test-model
	@$(MODEL) run

compare: reproduce
	@$(MODEL) compare

record: reproduce
	@$(MODEL) record

figures:
	@$(MODEL) figures

manuscript:
	@$(BOOK) assemble

pdf: manuscript
	@$(BOOK) convert "$(INKSCAPE)"
	@"$(PANDOC)" $(MS) \
		$(FLAGS) \
		--defaults=$(PUB)/paperback.yaml \
		--output=$(TEX)
	@$(BOOK) typeset "$(LATEXMK)"

epub: manuscript
	@"$(PANDOC)" $(MS) \
		$(FLAGS) \
		--defaults=$(PUB)/ebook.yaml \
		--defaults=$(BUILD)/edition.yaml \
		--output=$(EPUB)
	@$(PYTHON) $(PUB)/check_epub.py $(EPUB)

epubcheck: epub
	@"$(EPUBCHECK)" -q $(EPUB)

paperback: pdf
	@$(PYTHON) $(PUB)/print_pdf.py $(PDF) $(PRINT) \
		--log $(BUILD)/manuscript.log

books: pdf epub

downloads: check books
	@$(BOOK) downloads

tag:
	@$(BOOK) pretag
	@git tag -a "$(TAG)" -m "Book edition $(TAG)"

push-tag:
	@$(BOOK) pretag
	@test "$$(git rev-parse '$(TAG)^{}')" = "$$(git rev-parse HEAD)"
	@git push --quiet origin "refs/tags/$(TAG)"
