# BaixaTudo backend: yt-dlp no servidor, igual aos sites de download
from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp
app=Flask(__name__);CORS(app)
@app.route('/baixar')
def baixar():
    url=request.args.get('url','')
    if not url.startswith('http'):return jsonify(erro='link invalido'),400
    try:
        with yt_dlp.YoutubeDL({'quiet':True,'format':'best[ext=mp4]/best','extractor_args':{'youtube':{'player_client':['android','web']}},'http_headers':{'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}}) as y:
            info=y.extract_info(url,download=False)
        opcoes=[]
        if info.get('url'):opcoes.append({'url':info['url'],'rotulo':info.get('title','video')})
        for f in (info.get('formats') or [])[-6:]:
            if f.get('url') and f.get('vcodec')!='none':
                opcoes.append({'url':f['url'],'rotulo':str(f.get('height') or '')+'p '+(f.get('ext') or '')})
        return jsonify(titulo=info.get('title'),opcoes=opcoes)
    except Exception as e:
        return jsonify(erro=str(e)[:200]),502
if __name__=='__main__':app.run(host='0.0.0.0',port=7860)
