#!/usr/bin/env python3
import json, pathlib, re, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent
MATRIX = pathlib.Path(r"C:\OpenCode\mp-tools\audit\skin_plugin_matrix.json")
SRC = ROOT / "Installer" / "Skin" / "Black Glass"
OUT = ROOT / "Skins"
FILES = ["MyFilms.xml","MyFilmsActors.xml","MyFilmsActorsInfo.xml","MyFilmsDetail.xml","MyFilmsDialogRating.xml","MyFilmsThumbs.xml"]
X_TAGS = {"posX","width","textureWidth","textureWidthBig","itemWidth","itemWidthBig","scrollbarWidth","textXOff","textXOff2","textXOff3","IconXOff","spinWidth","spinPosX","buttonX","buttonwidth","thumbWidth","thumbWidthBig","thumbPosX","thumbPosXBig","zoomXPixels","left","right","spacing","spaceBetweenItems"}
Y_TAGS = {"posY","height","textureHeight","textureHeightBig","itemHeight","itemHeightBig","scrollbarHeight","textYOff","textYOff2","textYOff3","IconYOff","spinHeight","spinPosY","buttonY","buttonheight","thumbHeight","thumbHeightBig","thumbPosY","thumbPosYBig","zoomYPixels","top","bottom"}
TAG_RE = re.compile(r"<([A-Za-z_][A-Za-z0-9_]*)>(\d+)</\1>")
def scale_xml(text, sx, sy):
    if sx == 1.0 and sy == 1.0: return text
    def repl(m):
        tag, value = m.group(1), int(m.group(2))
        if value == 0: return m.group(0)
        if tag in X_TAGS: factor = sx
        elif tag in Y_TAGS: factor = sy
        else: return m.group(0)
        return "<%s>%d</%s>" % (tag, max(1, int(round(value * factor))), tag)
    return TAG_RE.sub(repl, text)
def main():
    data = json.load(open(MATRIX, encoding="utf-8"))
    made = 0
    for item in data["skins"]:
        skin = item["skin"]
        w, h = [int(x) for x in item["resolution"].split("x")]
        sx, sy = w / 1920.0, h / 1080.0
        d = OUT / skin
        if d.exists(): shutil.rmtree(d)
        (d / "Media").mkdir(parents=True, exist_ok=True)
        for name in FILES:
            text = (SRC / name).read_text(encoding="utf-8-sig")
            out = scale_xml(text, sx, sy)
            skinroot = pathlib.Path("C:/OpenCode/audit-full-x64/data/skin") / skin
            lines = []
            for line in out.splitlines(True):
                if "<import>" in line and ".xml</import>" in line:
                    imp = line.split("<import>", 1)[1].split("</import>", 1)[0].strip()
                    if not (skinroot / imp).exists():
                        continue
                lines.append(line)
            out = "".join(lines)
            if skin == "aMPed":
                out = out.replace("<controls>", "<controls>" + chr(10) + "    <import>aMPed.settings.xml</import>", 1)
            if name == "MyFilms.xml":
                stubs = []
                types = {8: "button", 22: "image", 36: "label", 37: "label", 38: "label", 39: "label", 40: "label", 41: "label", 2001: "image", 2002: "image", 2003: "image", 2080: "image"}
                for sid, typ in types.items():
                    stubs.append(f"""    <control>
      <description>compat stub {sid}</description>
      <type>{typ}</type>
      <id>{sid}</id>
      <posX>0</posX>
      <posY>0</posY>
      <width>1</width>
      <height>1</height>
      <visible>no</visible>
    </control>
""")
                out = out.replace("  </controls>", "".join(stubs) + "  </controls>")
            (d / name).write_text(out, encoding="utf-8")
        shutil.copytree(SRC / "Media", d / "Media", dirs_exist_ok=True)
        made += 1
    print("total", made)
if __name__ == "__main__": main()
