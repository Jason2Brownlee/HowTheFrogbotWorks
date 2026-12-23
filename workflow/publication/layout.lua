-- Format-specific presentation. No scientific values or prose are rewritten.
local latex = FORMAT:match('latex') ~= nil
local function tex(s) return pandoc.RawBlock('latex', s) end
local function inline_tex(s) return pandoc.RawInline('latex', s) end
local function stringify(x) return pandoc.utils.stringify(x) end
local function latex_text(inlines)
  return pandoc.write(pandoc.Pandoc({pandoc.Plain(inlines)}), 'latex'):gsub('%s+$','')
end

local function title_block(h)
  if latex then
    return tex('\\booklabel{' .. h.identifier .. '}{' .. latex_text(h.content) .. '}')
  end
  return pandoc.Div({pandoc.Para({pandoc.Strong(h.content)})}, pandoc.Attr(h.identifier, {'object-title'}))
end

-- Column widths follow content. Pandoc's own widths follow the Markdown
-- separator dashes, which squeeze prose columns on a page or a narrow screen.
local function proportional_columns(t)
  local n = #t.colspecs
  local weights = {}
  -- A higher floor on screen keeps numbers and short headings on one line.
  local floor = latex and 5 or 8
  for j=1,n do weights[j] = 1 end
  local function measure(rows)
    for _, row in ipairs(rows) do
      for j, cell in ipairs(row.cells) do
        local s = stringify(cell.contents)
        local longest = 0
        for word in s:gmatch('%S+') do longest = math.max(longest, #word) end
        local score = math.max(math.min(longest, 24), math.sqrt(math.min(#s, 180))*1.8, floor)
        weights[j] = math.max(weights[j], score)
      end
    end
  end
  measure(t.head.rows)
  for _, body in ipairs(t.bodies) do measure(body.body) end
  local total = 0
  for _, w in ipairs(weights) do total = total + w end
  for j=1,n do t.colspecs[j] = {t.colspecs[j][1], weights[j]/total} end
  return n
end

function Pandoc(doc)
  -- Code stays unhighlighted. Dropping the language class does this on every
  -- Pandoc version; the defaults-file settings for it differ between releases.
  doc = doc:walk({CodeBlock = function(block) block.classes = {}; return block end})
  local blocks = doc.blocks
  local out = pandoc.List()
  local current = ''
  local i = 1
  while i <= #blocks do
    local b = blocks[i]
    if b.t == 'RawBlock' and b.format == 'latex' and not latex then
      -- Do not create empty XHTML spine items from print-only matter commands.
    elseif b.t == 'Header' and b.level == 1 then
      current = b.identifier
      local text = stringify(b.content)
      local label, name = text:match('^(Chapter %d+): (.+)$')
      if not label then label, name = text:match('^(Appendix %u) — (.+)$') end
      if latex and label then
        b.content = pandoc.Inlines({pandoc.Str(name)})
      elseif label then
        b.content = pandoc.Inlines({pandoc.Span({pandoc.Str(label)}, pandoc.Attr('', {'chapter-kicker'})), pandoc.Space(), pandoc.Str(name)})
      end
      if latex and current == '00-copyright' then
        out:insert(tex('\\clearpage\\thispagestyle{empty}\\phantomsection\\label{00-copyright}'))
      elseif latex and b.classes:includes('unnumbered') then
        -- Pandoc's unnumbered chapters do not set a running mark.
        out:insert(b)
        out:insert(tex('\\markboth{' .. latex_text(b.content) .. '}{}'))
      else
        out:insert(b)
      end
    elseif b.t == 'Header' and b.level == 6 and stringify(b.content):match('^Figure ') then
      local image, note = blocks[i+1], blocks[i+2]
      assert(image and image.t == 'Para' and image.content[1].t == 'Image', 'Expected figure image after ' .. b.identifier)
      assert(note and note.t == 'Para', 'Expected figure caption after ' .. b.identifier)
      if latex then
        local img = image.content[1]
        img.src = img.src:gsub('^static/figures/', 'build/figures/'):gsub('%.svg$', '.pdf')
        out:insert(tex('\\begin{bookfigure}'))
        out:insert(title_block(b))
        out:insert(image)
        out:insert(tex('\\par\\raggedright'))
        out:insert(note)
        out:insert(tex('\\end{bookfigure}'))
      else
        out:insert(pandoc.Div({title_block(b), image, note}, pandoc.Attr('', {'figure-block'})))
      end
      i = i + 2
    elseif b.t == 'Header' and b.level == 6 then
      out:insert(title_block(b))
    elseif b.t == 'Table' and not latex then
      proportional_columns(b)
      out:insert(b)
    elseif b.t == 'Table' then
      -- Explicit proportional columns enable wrapping, while longtable repeats headers.
      local n = proportional_columns(b)
      out:insert(tex('\\begingroup\\' .. (n >= 6 and 'footnotesize\\setlength{\\tabcolsep}{2pt}' or 'small')))
      out:insert(b)
      out:insert(tex('\\endgroup'))
    else
      if latex and current == '00-copyright' and b.t == 'Header' then
        out:insert(pandoc.Para({pandoc.Strong(b.content)}))
      else out:insert(b) end
    end
    i = i + 1
  end
  doc.blocks = out
  return doc
end
