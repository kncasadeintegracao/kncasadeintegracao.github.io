python3 sonhos.py || exit 1
python3 monta_sonhos.py 0 2 & python3 monta_sonhos.py 1 2 & wait; printf "file s00.mp4\nfile s01.mp4\n" > ls.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i ls.txt -i sonhos.wav -af apad -shortest -c:v copy -c:a aac -b:a 160k -map_metadata -1 -movflags +faststart ap/Reels_Kitty_Sonhos_2027.mp4 && echo PRONTO
