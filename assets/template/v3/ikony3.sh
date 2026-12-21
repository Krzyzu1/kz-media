#!/bin/bash
# Zestaw ikon v3 "naklejki" (Higgsfield gpt_image_2_5, 21.12.2026). Tnie arkusze na ikony3/<nazwa>.png
set -e
B=https://d8j0ntlcm91z4.cloudfront.net/user_3FWzvcvRGVAXn9M6g4SysHxgxs3
mkdir -p ikony3
# arkusz:kolumny:nazwy
S=(
 "hf_20261221_100140_3e3ba17d-6d9e-4ca6-a5e5-5a33a03ffcd1.png:2:lupa telefon kalendarz dymek"
 "hf_20261221_100441_60b461ef-dafc-4ede-9610-1e90da48ea8a.png:3:aparat gwiazda klepsydra koperta lista puchar kursor tarcza ostrzezenie"
 "hf_20261221_100443_fa4c1c20-d13e-4c37-83d5-2ade746d7e2d.png:3:laptop rakieta zarowka wykres pinezka koszyk zebatka klodka link"
 "hf_20261221_100450_80c43df8-2e2e-42b4-89ff-cf0216b3f1e0.png:3:dom klucz megafon serce stoper kalkulator notes uscisk iskra"
 "hf_20261221_100452_e7ace11f-c391-4eac-8bb9-c2c8adff4f54.png:3:okno formularz opinie pedzel globus dzwonek prezent strzalka play"
)
k=0
for e in "${S[@]}"; do
  f=${e%%:*}; r=${e#*:}; n=${r%%:*}; names=(${r#*:})
  [ -f s3_$k.png ] || curl -sf -o s3_$k.png $B/$f
  W=$(identify -format %w s3_$k.png); C=$((W/n)); i=0
  for name in "${names[@]}"; do
    convert s3_$k.png -crop ${C}x${C}+$(( (i%n)*C ))+$(( (i/n)*C )) +repage -trim +repage -bordercolor none -border 24 ikony3/$name.png
    i=$((i+1))
  done
  k=$((k+1))
done
ls ikony3 | wc -l
