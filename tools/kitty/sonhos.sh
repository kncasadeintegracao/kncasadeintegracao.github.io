python3 sonhos3.py || exit 1
python3 monta_s3.py 0 2 & python3 monta_s3.py 1 2 & wait; printf "file s30.mp4\nfile s31.mp4\n" > l3.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l3.txt -i sonhos3.wav -af apad -shortest -c:v copy -c:a aac -b:a 160k -map_metadata -1 -movflags +faststart ap/Reels_Kitty_Sonhos_2027_ironica.mp4 && echo PRONTO
