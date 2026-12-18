Diagram UML RentGear (setelah deposit uang diganti jaminan kartu identitas)
==========================================================================

File:
- class_diagram.svg / .png    : Class Diagram (ada class Jaminan, deposit dihapus)
- use_case_diagram.svg / .png : Use Case Diagram (ada Input Jaminan Kartu Identitas)
- activity_diagram.svg / .png : Activity Diagram (ada langkah pilih & isi kartu jaminan)
- generate_uml.py             : generator ketiga diagram (SVG)

Mengubah / membuat ulang diagram:
1. Edit generate_uml.py bila perlu.
2. Jalankan: python3 generate_uml.py
3. Render SVG ke PNG dengan Chrome headless, contoh:

   CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
   for f in class_diagram:1920x960 use_case_diagram:1540x1060 activity_diagram:1540x1530; do
     name="${f%%:*}"; size="${f##*:}"
     w="${size%x*}"; h="${size#*x}"
     "$CHROME" --headless=new --disable-gpu --hide-scrollbars \
       --force-device-scale-factor=1.5 --window-size="$w,$h" \
       --screenshot="$PWD/$name.png" "file://$PWD/$name.svg"
   done
