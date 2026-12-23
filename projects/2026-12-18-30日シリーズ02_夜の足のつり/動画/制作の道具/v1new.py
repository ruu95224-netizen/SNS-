import sys
from pathlib import Path
from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
V=Path(sys.argv[1]); t=sys.argv[2]
ort=Onnxruntime.load_once(filename=str(V/'core/voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so'))
syn=Synthesizer(ort, OpenJtalk(str(V/'core/open_jtalk_dic_utf_8-1.11')))
with VoiceModelFile.open(str(V/'core/vvm-repo/vvms/15.vvm')) as m: syn.load_voice_model(m)
q=syn.create_audio_query(t,13)
print('/'.join(''.join(m.text for m in ap.moras) for ap in q.accent_phrases))
q.speed_scale=1.15
Path('voice/v1.wav').write_bytes(syn.synthesis(q,13))
