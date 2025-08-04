import torch
import pandas as pd
import whisper
import time
from pytubefix import YouTube
from pydub import AudioSegment
from tkinter import *


pd.options.display.max_rows = 10000
pd.options.display.max_colwidth = 100000
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

import ipywidgets as widgets

languages = {"af_za": "Afrikaans", "am_et": "Amharic", "ar_eg": "Arabic", "as_in": "Assamese", "az_az": "Azerbaijani", "be_by": "Belarusian", "bg_bg": "Bulgarian", "bn_in": "Bengali", "bs_ba": "Bosnian", "ca_es": "Catalan", "cmn_hans_cn": "Chinese", "cs_cz": "Czech", "cy_gb": "Welsh", "da_dk": "Danish", "de_de": "German", "el_gr": "Greek", "en_us": "English", "es_419": "Spanish", "et_ee": "Estonian", "fa_ir": "Persian", "fi_fi": "Finnish", "fil_ph": "Tagalog", "fr_fr": "French", "gl_es": "Galician", "gu_in": "Gujarati", "ha_ng": "Hausa", "he_il": "Hebrew", "hi_in": "Hindi", "hr_hr": "Croatian", "hu_hu": "Hungarian", "hy_am": "Armenian", "id_id": "Indonesian", "is_is": "Icelandic", "it_it": "Italian", "ja_jp": "Japanese", "jv_id": "Javanese", "ka_ge": "Georgian", "kk_kz": "Kazakh", "km_kh": "Khmer", "kn_in": "Kannada", "ko_kr": "Korean", "lb_lu": "Luxembourgish", "ln_cd": "Lingala", "lo_la": "Lao", "lt_lt": "Lithuanian", "lv_lv": "Latvian", "mi_nz": "Maori", "mk_mk": "Macedonian", "ml_in": "Malayalam", "mn_mn": "Mongolian", "mr_in": "Marathi", "ms_my": "Malay", "mt_mt": "Maltese", "my_mm": "Myanmar", "nb_no": "Norwegian", "ne_np": "Nepali", "nl_nl": "Dutch", "oc_fr": "Occitan", "pa_in": "Punjabi", "pl_pl": "Polish", "ps_af": "Pashto", "pt_br": "Portuguese", "ro_ro": "Romanian", "ru_ru": "Russian", "sd_in": "Sindhi", "sk_sk": "Slovak", "sl_si": "Slovenian", "sn_zw": "Shona", "so_so": "Somali", "sr_rs": "Serbian", "sv_se": "Swedish", "sw_ke": "Swahili", "ta_in": "Tamil", "te_in": "Telugu", "tg_tj": "Tajik", "th_th": "Thai", "tr_tr": "Turkish", "uk_ua": "Ukrainian", "ur_pk": "Urdu", "uz_uz": "Uzbek", "vi_vn": "Vietnamese", "yo_ng": "Yoruba"}
selection = widgets.Dropdown(
    options=[("Select language", None), ("----------", None)] + sorted([(f"{v} ({k})", k) for k, v in languages.items()]),
    value="cmn_hans_cn",
    description='Language:',
    disabled=False,
)
lang = selection.value
language = languages[lang]

root = Tk()
root.title("Youtube transcribe and translation (Chinese to English)")
root.geometry("400x300")

#get url
label = Label(root, text='Please place your youtube url here')
label.pack()
url = StringVar()
input = Entry(root, textvariable=url)
input.pack()

#choose translate or transcibe
selected_option = StringVar()
radio1 = Radiobutton(root, text="translate", variable=selected_option, value="translate")
radio1.pack()
radio2 = Radiobutton(root, text="transcribe", variable=selected_option, value="transcibe")
radio2.pack()

def run():
    global url, selected_option
    url = url.get()
    yt = YouTube(url)
    audio_stream = yt.streams.filter(only_audio=True).first()
    audio_stream.download(filename="audio")
    audio_file = AudioSegment.from_file("audio")
    print(audio_file)
    mp3_file = audio_file.export("audio.mp3", format="mp3")
    choice = selected_option.get()
    output = Text(root)
    output.pack()
    if choice =='translate':
        print('success')
        translations = []
        model = whisper.load_model("turbo", download_root='whisper_model')
        options = dict(language=language, beam_size=5, best_of=5)
        translate_options = dict(task="translate", **options)
        translation = model.transcribe("audio.mp3", **translate_options)["text"]
        translations.append(translation)
        output.insert(END, translations)
    elif choice =='transcribe':
        transcriptions = []
        model = whisper.load_model("turbo", download_root='whisper_model')
        options = dict(language=language, beam_size=5, best_of=5)
        transcribe_options = dict(task="transcribe", **options)
        transcription = model.transcribe("audio.mp3", **transcribe_options)["text"]
        transcriptions.append(transcription)
        output.insert(END, transcriptions)
    else:
        output.insert(END, None)
    
    
#start button
start = Button(root, text='Start', command=run)
start.pack()


root.mainloop()