"""Per-cell VLM tags, BALNEO batch 5: f82r, f82v, f83r. Fixed C3 vocab. Descriptive only.
 f82r = arcs spanning top from nymph ('rainbow' arcs) + ornate VESSELS (r1c0,r1c2 -> container,
        first in balneo) + nymph w/ spray ending in blue starburst (r2) + heart-on-stem object
        (r3c0) + labelled nymph row w/ vertical fountain (r5) + green pool w/ nymph queue (r6-r7); fol 82.
 f82v = 'rainbow' page: nymphs w/ tubes + cloud-couch top + red/yellow RAINBOW under scaly
        cloud-band (r0c4) + basin-nymphs both margins (green hoop r3c1) + quadruped right margin
        (r4c5 -> animal) + DOUBLE green/blue rainbow arcs over bottom pool (r6c2-c3) + green pool bottom.
 f83r = chain of nymphs w/ sprays/scaly basins down left margin + great arc-tube between two
        nymphs (r4) + blue jets left (r5c0) + snaking tube to blue fringed burst (r5c2-r6c2); fol 83."""
import sys, os, csv, pickle, glob, re
sys.path.insert(0,'.'); import vms_grid_pipeline as P

TAGS = {
 "f82r": {
  "f82r_r0c0":["nymph"],"f82r_r0c1":["diagram_line"],"f82r_r0c2":["diagram_line"],
  "f82r_r0c3":["diagram_line"],"f82r_r0c4":["text_only"],"f82r_r0c5":["margin_empty"],
  "f82r_r1c0":["container"],"f82r_r1c1":["text_only"],"f82r_r1c2":["container"],
  "f82r_r1c3":["text_only"],"f82r_r1c4":["nymph"],"f82r_r1c5":["margin_empty"],
  "f82r_r2c0":["nymph"],"f82r_r2c1":["tube_pipe"],"f82r_r2c2":["diagram_line"],
  "f82r_r2c3":["text_only"],"f82r_r2c4":["nymph"],"f82r_r2c5":["margin_empty"],
  "f82r_r3c0":["diagram_line"],"f82r_r3c1":["text_only"],"f82r_r3c2":["text_only"],
  "f82r_r3c3":["text_only"],"f82r_r3c4":["tube_pipe"],"f82r_r3c5":["margin_empty"],
  "f82r_r4c0":["text_only"],"f82r_r4c1":["text_only"],"f82r_r4c2":["text_only"],
  "f82r_r4c3":["text_only"],"f82r_r4c4":["text_only"],"f82r_r4c5":["margin_empty"],
  "f82r_r5c0":["nymph"],"f82r_r5c1":["nymph"],"f82r_r5c2":["nymph"],
  "f82r_r5c3":["tube_pipe"],"f82r_r5c4":["text_only"],"f82r_r5c5":["margin_empty"],
  "f82r_r6c0":["nymph"],"f82r_r6c1":["pool_water"],"f82r_r6c2":["nymph"],
  "f82r_r6c3":["nymph"],"f82r_r6c4":["nymph"],"f82r_r6c5":["margin_empty"],
  "f82r_r7c0":["pool_water"],"f82r_r7c1":["nymph"],"f82r_r7c2":["nymph"],
  "f82r_r7c3":["pool_water"],"f82r_r7c4":["margin_empty"],"f82r_r7c5":["margin_empty"],
 },
 "f82v": {
  "f82v_r0c0":["margin_empty"],"f82v_r0c1":["nymph"],"f82v_r0c2":["text_only"],
  "f82v_r0c3":["nymph"],"f82v_r0c4":["diagram_line"],"f82v_r0c5":["nymph"],
  "f82v_r1c0":["margin_empty"],"f82v_r1c1":["nymph"],"f82v_r1c2":["text_only"],
  "f82v_r1c3":["text_only"],"f82v_r1c4":["text_only"],"f82v_r1c5":["nymph"],
  "f82v_r2c0":["margin_empty"],"f82v_r2c1":["margin_empty"],"f82v_r2c2":["text_only"],
  "f82v_r2c3":["text_only"],"f82v_r2c4":["text_only"],"f82v_r2c5":["text_only"],
  "f82v_r3c0":["margin_empty"],"f82v_r3c1":["nymph"],"f82v_r3c2":["text_only"],
  "f82v_r3c3":["text_only"],"f82v_r3c4":["text_only"],"f82v_r3c5":["nymph"],
  "f82v_r4c0":["margin_empty"],"f82v_r4c1":["margin_empty"],"f82v_r4c2":["text_only"],
  "f82v_r4c3":["text_only"],"f82v_r4c4":["text_only"],"f82v_r4c5":["animal"],
  "f82v_r5c0":["margin_empty"],"f82v_r5c1":["margin_empty"],"f82v_r5c2":["text_only"],
  "f82v_r5c3":["text_only"],"f82v_r5c4":["text_only"],"f82v_r5c5":["nymph"],
  "f82v_r6c0":["margin_empty"],"f82v_r6c1":["nymph"],"f82v_r6c2":["diagram_line"],
  "f82v_r6c3":["diagram_line"],"f82v_r6c4":["nymph"],"f82v_r6c5":["pool_water"],
  "f82v_r7c0":["margin_empty"],"f82v_r7c1":["pool_water"],"f82v_r7c2":["pool_water"],
  "f82v_r7c3":["pool_water"],"f82v_r7c4":["pool_water"],"f82v_r7c5":["pool_water"],
 },
 "f83r": {
  "f83r_r0c0":["nymph"],"f83r_r0c1":["text_only"],"f83r_r0c2":["text_only"],
  "f83r_r0c3":["text_only"],"f83r_r0c4":["text_only"],"f83r_r0c5":["margin_empty"],
  "f83r_r1c0":["nymph"],"f83r_r1c1":["text_only"],"f83r_r1c2":["text_only"],
  "f83r_r1c3":["text_only"],"f83r_r1c4":["text_only"],"f83r_r1c5":["margin_empty"],
  "f83r_r2c0":["nymph"],"f83r_r2c1":["text_only"],"f83r_r2c2":["text_only"],
  "f83r_r2c3":["text_only"],"f83r_r2c4":["text_only"],"f83r_r2c5":["margin_empty"],
  "f83r_r3c0":["nymph"],"f83r_r3c1":["text_only"],"f83r_r3c2":["text_only"],
  "f83r_r3c3":["text_only"],"f83r_r3c4":["text_only"],"f83r_r3c5":["margin_empty"],
  "f83r_r4c0":["nymph"],"f83r_r4c1":["tube_pipe"],"f83r_r4c2":["nymph"],
  "f83r_r4c3":["text_only"],"f83r_r4c4":["text_only"],"f83r_r4c5":["margin_empty"],
  "f83r_r5c0":["tube_pipe"],"f83r_r5c1":["text_only"],"f83r_r5c2":["tube_pipe"],
  "f83r_r5c3":["text_only"],"f83r_r5c4":["text_only"],"f83r_r5c5":["margin_empty"],
  "f83r_r6c0":["text_only"],"f83r_r6c1":["text_only"],"f83r_r6c2":["tube_pipe"],
  "f83r_r6c3":["text_only"],"f83r_r6c4":["text_only"],"f83r_r6c5":["margin_empty"],
  "f83r_r7c0":["margin_empty"],"f83r_r7c1":["margin_empty"],"f83r_r7c2":["margin_empty"],
  "f83r_r7c3":["margin_empty"],"f83r_r7c4":["margin_empty"],"f83r_r7c5":["margin_empty"],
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
