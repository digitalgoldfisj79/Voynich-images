"""Per-cell VLM tags, BALNEO batch 4: f80v, f81r, f81v. Fixed C3 vocab. Descriptive only.
 f80v = crowned/basin nymphs both margins + SCALY BEAST (pangolin-like creature r2c1 -> animal)
        + scalloped canopy w/ blue spray (r1c1) + blue pool sweeping bottom row; text center.
 f81r = TWO green pools of bathing nymphs (top r0-r1, bottom r5-r6) connected by stream/pipe
        down left margin; text middle; foliation 81.
 f81v = text upper half + large green pool w/ TWO ROWS of nymphs (r4-r6, c2-c5) in scalloped rim,
        fed by green stream at c1, outflow tube at right end; isolated label r5c1."""
import sys, os, csv, pickle, glob, re
sys.path.insert(0,'.'); import vms_grid_pipeline as P

TAGS = {
 "f80v": {
  "f80v_r0c0":["margin_empty"],"f80v_r0c1":["nymph"],"f80v_r0c2":["text_only"],
  "f80v_r0c3":["text_only"],"f80v_r0c4":["text_only"],"f80v_r0c5":["nymph"],
  "f80v_r1c0":["margin_empty"],"f80v_r1c1":["pool_water"],"f80v_r1c2":["text_only"],
  "f80v_r1c3":["text_only"],"f80v_r1c4":["text_only"],"f80v_r1c5":["text_only"],
  "f80v_r2c0":["margin_empty"],"f80v_r2c1":["animal"],"f80v_r2c2":["text_only"],
  "f80v_r2c3":["text_only"],"f80v_r2c4":["text_only"],"f80v_r2c5":["text_only"],
  "f80v_r3c0":["margin_empty"],"f80v_r3c1":["nymph"],"f80v_r3c2":["text_only"],
  "f80v_r3c3":["text_only"],"f80v_r3c4":["text_only"],"f80v_r3c5":["nymph"],
  "f80v_r4c0":["margin_empty"],"f80v_r4c1":["nymph"],"f80v_r4c2":["text_only"],
  "f80v_r4c3":["text_only"],"f80v_r4c4":["text_only"],"f80v_r4c5":["nymph"],
  "f80v_r5c0":["margin_empty"],"f80v_r5c1":["tube_pipe"],"f80v_r5c2":["text_only"],
  "f80v_r5c3":["text_only"],"f80v_r5c4":["text_only"],"f80v_r5c5":["nymph"],
  "f80v_r6c0":["margin_empty"],"f80v_r6c1":["nymph"],"f80v_r6c2":["text_only"],
  "f80v_r6c3":["text_only"],"f80v_r6c4":["text_only"],"f80v_r6c5":["nymph"],
  "f80v_r7c0":["margin_empty"],"f80v_r7c1":["pool_water"],"f80v_r7c2":["pool_water"],
  "f80v_r7c3":["pool_water"],"f80v_r7c4":["pool_water"],"f80v_r7c5":["pool_water"],
 },
 "f81r": {
  "f81r_r0c0":["margin_empty"],"f81r_r0c1":["nymph"],"f81r_r0c2":["nymph"],
  "f81r_r0c3":["nymph"],"f81r_r0c4":["text_only"],"f81r_r0c5":["margin_empty"],
  "f81r_r1c0":["tube_pipe"],"f81r_r1c1":["nymph"],"f81r_r1c2":["nymph"],
  "f81r_r1c3":["pool_water"],"f81r_r1c4":["margin_empty"],"f81r_r1c5":["margin_empty"],
  "f81r_r2c0":["tube_pipe"],"f81r_r2c1":["text_only"],"f81r_r2c2":["text_only"],
  "f81r_r2c3":["text_only"],"f81r_r2c4":["margin_empty"],"f81r_r2c5":["margin_empty"],
  "f81r_r3c0":["tube_pipe"],"f81r_r3c1":["text_only"],"f81r_r3c2":["text_only"],
  "f81r_r3c3":["text_only"],"f81r_r3c4":["margin_empty"],"f81r_r3c5":["margin_empty"],
  "f81r_r4c0":["tube_pipe"],"f81r_r4c1":["text_only"],"f81r_r4c2":["text_only"],
  "f81r_r4c3":["text_only"],"f81r_r4c4":["margin_empty"],"f81r_r4c5":["margin_empty"],
  "f81r_r5c0":["tube_pipe"],"f81r_r5c1":["nymph"],"f81r_r5c2":["text_only"],
  "f81r_r5c3":["text_only"],"f81r_r5c4":["margin_empty"],"f81r_r5c5":["margin_empty"],
  "f81r_r6c0":["margin_empty"],"f81r_r6c1":["nymph"],"f81r_r6c2":["nymph"],
  "f81r_r6c3":["nymph"],"f81r_r6c4":["margin_empty"],"f81r_r6c5":["margin_empty"],
  "f81r_r7c0":["margin_empty"],"f81r_r7c1":["margin_empty"],"f81r_r7c2":["margin_empty"],
  "f81r_r7c3":["margin_empty"],"f81r_r7c4":["margin_empty"],"f81r_r7c5":["margin_empty"],
 },
 "f81v": {
  "f81v_r0c0":["margin_empty"],"f81v_r0c1":["margin_empty"],"f81v_r0c2":["text_only"],
  "f81v_r0c3":["text_only"],"f81v_r0c4":["text_only"],"f81v_r0c5":["text_only"],
  "f81v_r1c0":["margin_empty"],"f81v_r1c1":["margin_empty"],"f81v_r1c2":["text_only"],
  "f81v_r1c3":["text_only"],"f81v_r1c4":["text_only"],"f81v_r1c5":["text_only"],
  "f81v_r2c0":["margin_empty"],"f81v_r2c1":["tube_pipe"],"f81v_r2c2":["text_only"],
  "f81v_r2c3":["text_only"],"f81v_r2c4":["text_only"],"f81v_r2c5":["text_only"],
  "f81v_r3c0":["margin_empty"],"f81v_r3c1":["tube_pipe"],"f81v_r3c2":["text_only"],
  "f81v_r3c3":["text_only"],"f81v_r3c4":["text_only"],"f81v_r3c5":["text_only"],
  "f81v_r4c0":["margin_empty"],"f81v_r4c1":["tube_pipe"],"f81v_r4c2":["nymph"],
  "f81v_r4c3":["nymph"],"f81v_r4c4":["nymph"],"f81v_r4c5":["nymph"],
  "f81v_r5c0":["margin_empty"],"f81v_r5c1":["text_only"],"f81v_r5c2":["nymph"],
  "f81v_r5c3":["nymph"],"f81v_r5c4":["nymph"],"f81v_r5c5":["nymph"],
  "f81v_r6c0":["margin_empty"],"f81v_r6c1":["margin_empty"],"f81v_r6c2":["pool_water"],
  "f81v_r6c3":["pool_water"],"f81v_r6c4":["pool_water"],"f81v_r6c5":["tube_pipe"],
  "f81v_r7c0":["margin_empty"],"f81v_r7c1":["margin_empty"],"f81v_r7c2":["margin_empty"],
  "f81v_r7c3":["margin_empty"],"f81v_r7c4":["margin_empty"],"f81v_r7c5":["tube_pipe"],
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
