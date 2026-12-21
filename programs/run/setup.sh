#!/bin/bash
# Prepare a fresh machine to take part in the O*NET run. Safe to run again.
set -e
command -v claude >/dev/null || { echo "claude command missing"; exit 1; }
need=0; for x in inkscape dot sox fluidsynth tesseract lilypond zstd pandoc soffice qpdf; do command -v $x >/dev/null || need=1; done
if [ $need = 1 ]; then
  export DEBIAN_FRONTEND=noninteractive; apt-get update -qq >/dev/null 2>&1 || true
  apt-get install -y -qq --no-install-recommends graphviz inkscape sox fluidsynth fluid-soundfont-gm tesseract-ocr lilypond sqlite3 zstd pandoc fonts-liberation2 fonts-dejavu fonts-noto-core fonts-noto-color-emoji fonts-open-sans fonts-roboto fonts-lato fonts-inter fonts-crosextra-carlito fonts-crosextra-caladea fonts-ebgaramond fonts-montserrat qpdf >/tmp/apt.log 2>&1 || tail -n 5 /tmp/apt.log
fi
pip install -q matplotlib scipy scikit-learn statsmodels seaborn networkx ezdxf shapely svgwrite cairosvg pymupdf sympy pulp icalendar mido pretty_midi music21 verovio opencv-python-headless weasyprint markdown qrcode graphviz tabulate pyyaml docxtpl vobject simpy xlrd pyproj fonttools pandas openpyxl python-docx python-pptx reportlab Pillow >/tmp/pip.log 2>&1 || tail -n 5 /tmp/pip.log
python3 - <<'PY'
import importlib.util, shutil
m = [x for x in 'matplotlib scipy sklearn statsmodels seaborn networkx ezdxf shapely svgwrite cairosvg pymupdf sympy pulp icalendar mido pretty_midi music21 verovio cv2 weasyprint markdown qrcode graphviz tabulate yaml docxtpl vobject simpy xlrd pyproj fontTools pandas openpyxl docx pptx reportlab PIL'.split() if not importlib.util.find_spec(x)]
c = [x for x in 'claude unshare inkscape dot sox fluidsynth tesseract lilypond zstd pandoc soffice qpdf pdftoppm ffmpeg'.split() if not shutil.which(x)]
print('ready' if not m and not c else f'missing modules {m} commands {c}')
PY
