#!/bin/sh
# Junta as 4 partes, põe a voz com passarinhos baixinhos ao fundo (aprovado em 23/12/2026) e gera Reels, stories e versão do site.
# Uso, na pasta do modelo: sh finaliza_fala.sh nome destino_sem_extensao   (ex.: brincar .../midia/kitty-habla/2027-01-14-brincar)
N=$1; D=$2; A=/home/claude/kncasadeintegracao.github.io/tools/pecas/ambiente.py
printf "file ${N}_p0.mp4\nfile ${N}_p1.mp4\nfile ${N}_p2.mp4\nfile ${N}_p3.mp4\n" > ${N}_l.txt
ffmpeg -v error -y -f concat -safe 0 -i ${N}_l.txt -c copy ${N}_v.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${N}_v.mp4)
python3 $A ${N}_fundo.wav $(python3 -c "print(int($DUR)+2)") passaros
ffmpeg -v error -y -i ${N}_v.mp4 -i ${N}.wav -i ${N}_fundo.wav -filter_complex "[2:a]volume=-16dB[b];[1:a]apad[v];[v][b]amix=inputs=2:duration=shortest:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest -map_metadata -1 -movflags +faststart $D.mp4
C=$(python3 -c "import json;print(json.load(open('$N.json'))[2]-0.3)")
ffmpeg -v error -y -ss 2.2 -i $D.mp4 -frames:v 1 -q:v 2 $D-capa.jpg
ffmpeg -v error -y -i $D.mp4 -t $C -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -map_metadata -1 -movflags +faststart $D-story1.mp4
ffmpeg -v error -y -ss $C -i $D.mp4 -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -map_metadata -1 -movflags +faststart $D-story2.mp4
ffmpeg -v error -y -i $D.mp4 -vf scale=720:1280 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k -map_metadata -1 -movflags +faststart $D-site.mp4
ffmpeg -v error -y -ss 2.2 -i $D.mp4 -frames:v 1 -vf scale=720:1280 -q:v 4 $D-site.jpg
for f in $D*; do echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)"; done
