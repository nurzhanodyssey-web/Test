"""Subtitles of video 6 -> project6/video6_en.srt (same rules as v3/srt3.py, times from project6/words.json)"""
import json
import os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(f"{R}/v3/srt3.py").read()
head, rest = src.split("W = [(w,", 1)
head = head.replace('TL = json.load(open(f"{R}/{PROJ}/timeline.json"))', "")
rest = rest.split("\n", 1)[1].replace('out = f"{R}/{REN}/final.srt"', 'out = f"{R}/project6/video6_en.srt"')
W6 = [(w["word"], w["start"], w["end"]) for w in json.load(open(f"{R}/project6/words.json"))]
exec(compile(head + "W = W6\n" + rest, f"{R}/v3/srt3.py", "exec"), {"__file__": f"{R}/v3/srt3.py", "W6": W6, "__name__": "srt6"})
