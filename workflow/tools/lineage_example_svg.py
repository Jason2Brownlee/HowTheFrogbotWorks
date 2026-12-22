from figkit import Figure, ROOT, lineage, functions
assert lineage('DropBackpack') == 'field'
assert lineage('crandom') == 'id'
f=Figure(720,225,'Two units of attribution','DropBackpack is classified as replaced but retains some matching id tokens; crandom is unchanged. Boxes are not scaled by token count.')
f.box(24,30,310,65,lineage('DropBackpack'),['DropBackpack()','Field’s code (replaced)'])
f.box(386,30,310,65,lineage('crandom'),['crandom()','id’s code (unchanged)'])
f.lines(179,127,['Function count: 1 Field','Token count: matching id text','may still be counted as id’s'],16)
f.lines(541,127,['Function count: 1 id','Token count: all tokens','count as id’s'],16)
f.text(360,205,'Equal box sizes do not imply equal amounts of code.',15)
f.write(ROOT/'static/figures/f42_lineage_units.svg')
