from pathlib import Path
import base64
p=Path(__file__).resolve().parent
s=(p/"page_template.html").read_text().replace("__MODEL__",(p/"model.js").read_text())
for token,filename in [("__ISO__","route-plan.svg"),("__MECH__","mechanical_layout.svg"),("__ELEC__","electrical_map.svg")]:
 data=(p.parent/"drawings"/filename).read_bytes()
 s=s.replace(token,"data:image/svg+xml;base64,"+base64.b64encode(data).decode())
(p.parent/"index.html").write_text(s)
