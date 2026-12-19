import sys, json
from pathlib import Path
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
V=Path(sys.argv[1]); out=Path(sys.argv[2]); jobs=json.loads(sys.argv[3])  # [[vvm, style_id, name, text, speed]]
ort=Onnxruntime.load_once(filename=str(V/'core/voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so'))
syn=Synthesizer(ort, OpenJtalk(str(V/'core/open_jtalk_dic_utf_8-1.11')))
loaded=set()
for vvm,sid,name,text,speed in jobs:
    if vvm not in loaded:
        with VoiceModelFile.open(str(V/'core/vvm-repo/vvms'/vvm)) as m: syn.load_voice_model(m)
        loaded.add(vvm)
    q=syn.create_audio_query(text, sid); q.speed_scale=speed
    (out/f'{name}.wav').write_bytes(syn.synthesis(q, sid))
    print('ok',name)
