"""Per-cell VLM tags, BALNEO batch 6 (final): f83v, f84r, f84v. Fixed C3 vocab. Descriptive only.
 f83v = 'twin green spheres': nymph pouring vessel top-left + perforated trough w/ droplets (r1c1)
        + mermaid-tailed basin nymph (r2c1) + TWO green spheres w/ scaly fringes flanked by pouring
        nymphs (r2) + nymph w/ blue-spotted flask (r4c4) + nymph riding green flow to blue terminus.
 f84r = scaly net canopy w/ blue droplets across full top row (fol 84) + green pool of ~10 nymphs
        beneath (r1) + second green nymph pool mid-page (r3, straddles r3/r4) + nymph cluster w/
        blue streams bottom-left (r5-r6) + left-margin stream connecting; text between.
 f84v = TWO blue pools of nymphs right side (upper r1c4-c5 under scaly inflow r0c5; lower r4c3-c5)
        + blue stream winding down right margin + isolated word-column r5c5 + quire mark r7c5."""
import sys, os, csv, pickle, glob, re
sys.path.insert(0,'.'); import vms_grid_pipeline as P

TAGS = {
 "f83v": {
  "f83v_r0c0":["margin_empty"],"f83v_r0c1":["nymph"],"f83v_r0c2":["text_only"],
  "f83v_r0c3":["text_only"],"f83v_r0c4":["text_only"],"f83v_r0c5":["text_only"],
  "f83v_r1c0":["margin_empty"],"f83v_r1c1":["tube_pipe"],"f83v_r1c2":["text_only"],
  "f83v_r1c3":["text_only"],"f83v_r1c4":["text_only"],"f83v_r1c5":["nymph"],
  "f83v_r2c0":["margin_empty"],"f83v_r2c1":["nymph"],"f83v_r2c2":["nymph"],
  "f83v_r2c3":["pool_water"],"f83v_r2c4":["pool_water"],"f83v_r2c5":["nymph"],
  "f83v_r3c0":["margin_empty"],"f83v_r3c1":["text_only"],"f83v_r3c2":["text_only"],
  "f83v_r3c3":["text_only"],"f83v_r3c4":["text_only"],"f83v_r3c5":["text_only"],
  "f83v_r4c0":["margin_empty"],"f83v_r4c1":["text_only"],"f83v_r4c2":["text_only"],
  "f83v_r4c3":["text_only"],"f83v_r4c4":["nymph"],"f83v_r4c5":["text_only"],
  "f83v_r5c0":["margin_empty"],"f83v_r5c1":["text_only"],"f83v_r5c2":["text_only"],
  "f83v_r5c3":["text_only"],"f83v_r5c4":["nymph"],"f83v_r5c5":["text_only"],
  "f83v_r6c0":["margin_empty"],"f83v_r6c1":["text_only"],"f83v_r6c2":["text_only"],
  "f83v_r6c3":["text_only"],"f83v_r6c4":["pool_water"],"f83v_r6c5":["pool_water"],
  "f83v_r7c0":["margin_empty"],"f83v_r7c1":["margin_empty"],"f83v_r7c2":["margin_empty"],
  "f83v_r7c3":["margin_empty"],"f83v_r7c4":["margin_empty"],"f83v_r7c5":["margin_empty"],
 },
 "f84r": {
  "f84r_r0c0":["diagram_line"],"f84r_r0c1":["diagram_line"],"f84r_r0c2":["diagram_line"],
  "f84r_r0c3":["diagram_line"],"f84r_r0c4":["diagram_line"],"f84r_r0c5":["diagram_line"],
  "f84r_r1c0":["nymph"],"f84r_r1c1":["nymph"],"f84r_r1c2":["nymph"],
  "f84r_r1c3":["nymph"],"f84r_r1c4":["nymph"],"f84r_r1c5":["margin_empty"],
  "f84r_r2c0":["tube_pipe"],"f84r_r2c1":["text_only"],"f84r_r2c2":["text_only"],
  "f84r_r2c3":["text_only"],"f84r_r2c4":["text_only"],"f84r_r2c5":["margin_empty"],
  "f84r_r3c0":["tube_pipe"],"f84r_r3c1":["nymph"],"f84r_r3c2":["nymph"],
  "f84r_r3c3":["nymph"],"f84r_r3c4":["nymph"],"f84r_r3c5":["margin_empty"],
  "f84r_r4c0":["tube_pipe"],"f84r_r4c1":["text_only"],"f84r_r4c2":["text_only"],
  "f84r_r4c3":["text_only"],"f84r_r4c4":["text_only"],"f84r_r4c5":["margin_empty"],
  "f84r_r5c0":["tube_pipe"],"f84r_r5c1":["nymph"],"f84r_r5c2":["text_only"],
  "f84r_r5c3":["text_only"],"f84r_r5c4":["text_only"],"f84r_r5c5":["margin_empty"],
  "f84r_r6c0":["nymph"],"f84r_r6c1":["nymph"],"f84r_r6c2":["nymph"],
  "f84r_r6c3":["text_only"],"f84r_r6c4":["text_only"],"f84r_r6c5":["margin_empty"],
  "f84r_r7c0":["tube_pipe"],"f84r_r7c1":["margin_empty"],"f84r_r7c2":["margin_empty"],
  "f84r_r7c3":["margin_empty"],"f84r_r7c4":["margin_empty"],"f84r_r7c5":["margin_empty"],
 },
 "f84v": {
  "f84v_r0c0":["margin_empty"],"f84v_r0c1":["margin_empty"],"f84v_r0c2":["margin_empty"],
  "f84v_r0c3":["margin_empty"],"f84v_r0c4":["text_only"],"f84v_r0c5":["tube_pipe"],
  "f84v_r1c0":["margin_empty"],"f84v_r1c1":["text_only"],"f84v_r1c2":["text_only"],
  "f84v_r1c3":["text_only"],"f84v_r1c4":["nymph"],"f84v_r1c5":["pool_water"],
  "f84v_r2c0":["margin_empty"],"f84v_r2c1":["text_only"],"f84v_r2c2":["text_only"],
  "f84v_r2c3":["text_only"],"f84v_r2c4":["text_only"],"f84v_r2c5":["tube_pipe"],
  "f84v_r3c0":["margin_empty"],"f84v_r3c1":["text_only"],"f84v_r3c2":["text_only"],
  "f84v_r3c3":["text_only"],"f84v_r3c4":["text_only"],"f84v_r3c5":["tube_pipe"],
  "f84v_r4c0":["margin_empty"],"f84v_r4c1":["text_only"],"f84v_r4c2":["text_only"],
  "f84v_r4c3":["nymph"],"f84v_r4c4":["nymph"],"f84v_r4c5":["nymph"],
  "f84v_r5c0":["margin_empty"],"f84v_r5c1":["text_only"],"f84v_r5c2":["text_only"],
  "f84v_r5c3":["text_only"],"f84v_r5c4":["nymph"],"f84v_r5c5":["text_only"],
  "f84v_r6c0":["margin_empty"],"f84v_r6c1":["text_only"],"f84v_r6c2":["text_only"],
  "f84v_r6c3":["text_only"],"f84v_r6c4":["text_only"],"f84v_r6c5":["tube_pipe"],
  "f84v_r7c0":["margin_empty"],"f84v_r7c1":["margin_empty"],"f84v_r7c2":["margin_empty"],
  "f84v_r7c3":["margin_empty"],"f84v_r7c4":["margin_empty"],"f84v_r7c5":["text_only"],
 },
}
for vf,tags in TAGS.items():
    assert len(tags)==48, f"{vf}: {len(tags)}"
    P.record_tags(vf,tags); print(f"recorded {vf}: 48 cells")
todo=pickle.load(open('state/tagging_todo.pkl','rb')); done=set(TAGS)
todo2=[vf for vf in todo if vf not in done]; P._save(todo2,'tagging_todo.pkl')
print(f"tagging_todo: {len(todo)} -> {len(todo2)}")
rows=[]
for pk in sorted(glob.glob('state/tags_*.pkl')):
    vf=re.match(r'tags_(.+)\.pkl',os.path.basename(pk)).group(1)
    t=pickle.load(open(pk,'rb')); gp=f'state/grid_{vf}.pkl'
    if not os.path.exists(gp): continue
    G=pickle.load(open(gp,'rb')); grid=G['grid']; cw=G.get('cellwords',{})
    cm={c['id']:c for c in grid['cells']}
    for cid,tg in t.items():
        c=cm.get(cid)
        if c: rows.append([vf,cid,c['row'],c['col'],c['x'],c['y'],c['w'],c['h'],len(cw.get(cid,[])),';'.join(tg)])
rows.sort(key=lambda r:(r[0],int(r[2]),int(r[3])))
with open('output/cell_tags.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['folio','cell_id','row','col','yale_x','yale_y','yale_w','yale_h','n_words','tags']); w.writerows(rows)
print(f"cell_tags.csv: {len(rows)} rows, {len(set(r[0] for r in rows))} folios")
