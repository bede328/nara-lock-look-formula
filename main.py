import os

FORMULA = """LOCK verbatim:Nara,8,round face,amber eyes,left-cheek mole,teal chin bob,fringe,yellow raincoat,red scarf,navy shorts,4-head body,teal/yellow/red.
1 REF sheet front/side/back/3-4+smile/frown/surprise,seed4177;upscale best2x=nara_ref.png.LoRA/adapter15crops wt.75 if avail,else image-ref.8.Lock wardrobe/props/bg plate/scene;vary action/expression.
2 SHOT:'Nara[LOCK],[action],[camera locked MS35mm],[light soft window],[style flat gouache,bold outlines],16:9' NEG:'new face/hair/outfit,extra fingers,text,morph'.Seed4177+shot#,ref per gen,start=prev end,cut on action,5s,24fps,keep eyeline.
3 SOUND one voice'Nara8 bright,lisp,150wpm',lines in 1 session,-16LUFS,.3s pauses;time dialogue to waveform,lip-sync closed M/B/P wide A/O.Music duck-18dB;ambience loop;SFX on action frame.
4 FINISH reject drift/flicker;inpaint face/hands,deflicker,interpolate24>48fps pans,upscale1080p.Export H.264 1080p24 16Mbps,AAC192k.
FIX drift>ref.9/less motion;outfit swap>repeat LOCK;lips>shift2f;flicker>deflicker."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
