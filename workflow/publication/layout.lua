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

-- Column widths in the EPUB follow content. Pandoc's own widths follow the Markdown
-- separator dashes, which squeeze prose columns on a narrow screen.
local function proportional_columns(t)
  local n = #t.colspecs
  local weights = {}
  -- The floor keeps numbers and short headings on one line.
  local floor = 8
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

-- XeLaTeX cannot read SVG. book.py converts every drawing to build/figures/,
-- so numbered figures and the unnumbered drawings both point there.
local function print_image(img)
  img.src = img.src:gsub('^static/figures/', 'build/figures/'):gsub('%.svg$', '.pdf')
  return img
end

-- Long identifiers may break after punctuation, with no hyphen, so nobody reads
-- an added character as part of a name. In the narrow columns of a table they may
-- also break before a capital. The penalties make this a last resort.
local function breakable_code(code, in_table)
  local text = code.text
  if utf8.len(text) ~= #text or #text < 9 then return nil end
  local out, start = pandoc.List(), 1
  for i = 3, #text - 3 do
    local a, b = text:sub(i, i), text:sub(i+1, i+1)
    local penalty = nil
    if a:match('[_./(,]') and b:match('[%w._]') then penalty = in_table and 500 or 150
    elseif in_table and a:match('%l') and b:match('%u') then penalty = 900 end
    if penalty and i - start >= 2 then
      out:insert(pandoc.Code(text:sub(start, i)))
      out:insert(inline_tex('\\penalty' .. penalty .. '{}'))
      start = i + 1
    end
  end
  if start == 1 then return nil end
  out:insert(pandoc.Code(text:sub(start)))
  return out
end

-- A drawing without a number is an image paragraph and then an italic caption.
local function is_drawing(b, note)
  return b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Image'
    and note and note.t == 'Para' and note.content[1].t == 'Emph'
end

-- Widths for a printed page. Each column starts with room for a word. Then width
-- moves between columns while that makes the table shorter. A long name that must
-- break counts as extra height, so names stay whole where the page allows it.
-- Rows may come from several tables that should share one set of widths.
local PAGE_CHARS = 95
local function page_columns(tables)
  local n = #tables[1].colspecs
  local need, full, cells = {}, {}, {}
  for j = 1, n do need[j], full[j] = 4, 4 end
  local function measure(rows)
    for _, row in ipairs(rows) do
      local sizes = {}
      for j, cell in ipairs(row.cells) do
        local width, longest = 0, 0
        -- Typewriter letters are wider than the text around them.
        pandoc.Div(cell.contents):walk({Code = function(c) width = width + #c.text * 0.2 end})
        local text = stringify(cell.contents)
        width = width + (utf8.len(text) or #text) + 1.5
        for word in text:gmatch('%S+') do
          longest = math.max(longest, (utf8.len(word) or #word) * 1.2 + 1.5)
        end
        need[j] = math.max(need[j], math.min(longest, j == 1 and 24 or 13))
        full[j] = math.max(full[j], width)
        sizes[j] = {width, longest}
      end
      cells[#cells+1] = sizes
    end
  end
  for _, t in ipairs(tables) do
    measure(t.head.rows)
    for _, body in ipairs(t.bodies) do measure(body.body) end
  end
  local wide, least = 0, 0
  for j = 1, n do wide = wide + full[j]; least = least + need[j] end
  local w = {}
  for j = 1, n do
    if wide <= PAGE_CHARS then w[j] = full[j] * PAGE_CHARS / wide
    else w[j] = need[j] * math.max(PAGE_CHARS / least, 1) end
  end
  local function height()
    local total = 0
    for _, sizes in ipairs(cells) do
      local lines = 1
      for j = 1, n do
        local cell = sizes[j][1] / w[j]
        if sizes[j][2] > w[j] then cell = cell + 1.5 end
        lines = math.max(lines, cell)
      end
      total = total + lines
    end
    return total
  end
  local best = height()
  for _ = 1, wide > PAGE_CHARS and 200 or 0 do
    local from, to, by, found = nil, nil, 0, best - 0.01
    for _, step in ipairs({1, 4, 9}) do
      for i = 1, n do
        for j = 1, n do
          if i ~= j and w[i] - step >= need[i] then
            w[i], w[j] = w[i] - step, w[j] + step
            local h = height()
            if h < found then from, to, by, found = i, j, step, h end
            w[i], w[j] = w[i] + step, w[j] - step
          end
        end
      end
    end
    if not from then break end
    w[from], w[to], best = w[from] - by, w[to] + by, found
  end
  local total = 0
  for j = 1, n do total = total + w[j] end
  for _, t in ipairs(tables) do
    for j = 1, n do t.colspecs[j] = {t.colspecs[j][1], w[j] / total} end
  end
end

-- An index split by letter is many tables with one header. They share widths.
local function size_tables(blocks)
  local groups, order, section = {}, {}, 0
  for i, b in ipairs(blocks) do
    if b.t == 'Header' and b.level <= 2 then section = section + 1 end
    if b.t == 'Table' then
      local key = i
      if blocks[i-1].t == 'Para' and #blocks[i-1].content == 1
         and blocks[i-1].content[1].t == 'Strong' then
        key = section .. '|'
        for _, cell in ipairs(b.head.rows[1].cells) do key = key .. stringify(cell.contents) .. '|' end
      end
      if not groups[key] then groups[key] = {}; order[#order+1] = key end
      table.insert(groups[key], b)
    end
  end
  for _, key in ipairs(order) do page_columns(groups[key]) end
end

-- Lines needed to hold a table's title, header and first two rows. longtable
-- cannot keep a title with its rows by itself. A line of text at \small holds
-- about PAGE_CHARS characters.
local function opening_lines(t)
  local total = 3
  local rows = {} -- a new list, so the table's own header is left alone
  for _, row in ipairs(t.head.rows) do rows[#rows+1] = row end
  for j = 1, 2 do rows[#rows+1] = t.bodies[1].body[j] end
  for _, row in ipairs(rows) do
    local lines = 1
    for j, cell in ipairs(row.cells) do
      local room = math.max(t.colspecs[j][2] * PAGE_CHARS - 2, 4)
      lines = math.max(lines, math.ceil(#stringify(cell.contents) * 1.15 / room))
    end
    total = total + lines + 0.4
  end
  return math.min(math.ceil(total), 30)
end

-- Ask for room before the next block. A heading just above moves with it.
local function reserve(out, lines)
  local at = #out + 1
  while at > 1 and out[at-1].t == 'Header' and out[at-1].level > 1 do
    at = at - 1
    lines = lines + 4
  end
  out:insert(at, tex('\\Needspace{' .. lines .. '\\baselineskip}'))
end

function Pandoc(doc)
  -- Code stays unhighlighted. Dropping the language class does this on every
  -- Pandoc version; the defaults-file settings for it differ between releases.
  doc = doc:walk({CodeBlock = function(block) block.classes = {}; return block end})
  if latex then
    doc = doc:walk({
      traverse = 'topdown',
      -- Headings also feed bookmarks and running heads. Leave them alone.
      Header = function(h) return h, false end,
      Image = print_image,
      Table = function(t)
        return t:walk({Code = function(code) return breakable_code(code, true) end}), false
      end,
      Code = function(code)
        local pieces = breakable_code(code)
        if pieces then return pieces, false end
      end
    })
  end
  local blocks = doc.blocks
  if latex then size_tables(blocks) end
  local out = pandoc.List()
  local current = ''
  local i = 1
  while i <= #blocks do
    local b = blocks[i]
    if b.t == 'RawBlock' and b.text == '\\endgroup' and current == '00-copyright' and latex then
      -- Only the PDF wraps code, so only the PDF explains the mark.
      out:insert(tex('A line of code that is wider than the page continues on the next line after the mark \\ensuremath{\\hookrightarrow}. The mark is not part of the code.'))
      out:insert(b)
    elseif b.t == 'RawBlock' and b.format == 'latex' and not latex then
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
    elseif latex and is_drawing(b, blocks[i+1]) then
      -- Keep the drawing and its caption on one page, as for a numbered figure.
      out:insert(tex('\\begin{bookfigure}'))
      out:insert(b)
      out:insert(tex('\\par\\raggedright'))
      out:insert(blocks[i+1])
      out:insert(tex('\\end{bookfigure}'))
      i = i + 1
    elseif b.t == 'Header' and b.level == 6 then
      local t = blocks[i+1]
      if latex and t and t.t == 'Table' then
        reserve(out, opening_lines(t))
      end
      out:insert(title_block(b))
    elseif latex and b.t == 'Para' and blocks[i+1] and blocks[i+1].t == 'CodeBlock' then
      -- Keep the line that introduces an excerpt with its first lines, and a
      -- short excerpt whole. The border needs one line more.
      local _, count = blocks[i+1].text:gsub('\n', '\n')
      local lines = math.min(count + 1, 14) + math.ceil(#stringify(b.content) / 85) + 3
      reserve(out, lines)
      out:insert(b)
    elseif latex and b.t == 'Header' and b.level > 1 and blocks[i+1] and blocks[i+1].t == 'CodeBlock' then
      -- The same for code directly under a heading.
      local _, count = blocks[i+1].text:gsub('\n', '\n')
      reserve(out, math.min(count + 1, 14) + 7)
      out:insert(b)
    elseif latex and b.t == 'Para' and blocks[i+1] and blocks[i+1].t == 'Para'
      and blocks[i+1].content[1].t == 'Math'
      and blocks[i+1].content[1].mathtype == 'DisplayMath' then
      reserve(out, 6 + math.ceil(#stringify(b.content) / 85))
      out:insert(b)
    elseif latex and b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Strong'
      and blocks[i+1] and blocks[i+1].t == 'Table' then
      -- A bold line that heads an untitled table, such as an index letter.
      reserve(out, opening_lines(blocks[i+1]))
      out:insert(b)
      out:insert(tex('\\nopagebreak'))
    elseif latex and current == '98-references' and b.t == 'Para' and b.content[1].t == 'Strong' then
      -- Keep a bibliography entry whole.
      local lines, j = 3, i + 1
      while blocks[j] and blocks[j].t == 'Para' do
        lines = lines + math.ceil(#stringify(blocks[j].content) / 80) + 0.5
        j = j + 1
      end
      reserve(out, math.min(math.ceil(lines), 20))
      out:insert(b)
    elseif latex and b.t == 'HorizontalRule' then
      -- A rule closes the entry above it, so it must not open a page.
      out:insert(tex('\\par\\nobreak\\vskip 12pt\\nobreak\\hbox to\\linewidth{\\hfil\\rule{.5\\linewidth}{.5pt}\\hfil}\\pagebreak[1]\\vskip 12pt'))
    elseif b.t == 'Table' and not latex then
      proportional_columns(b)
      out:insert(b)
    elseif b.t == 'Table' then
      -- Explicit column widths enable wrapping, while longtable repeats headers.
      local n = #b.colspecs
      out:insert(tex('\\begingroup\\' .. (n >= 6 and 'footnotesize\\setlength{\\tabcolsep}{4pt}' or 'small')))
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
