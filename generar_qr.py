"""Genera PNG imprimibles: pip install qrcode[pil] ; python generar_qr.py URL_PUBLICA"""
import sys, json
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, urlencode
import qrcode
from PIL import Image, ImageDraw, ImageFont
if len(sys.argv)!=2: raise SystemExit('Uso: python generar_qr.py https://usuario.github.io/repuestos-ssa/')
u=urlsplit(sys.argv[1]); assert u.scheme in ('http','https') and u.netloc, 'URL no válida'
path=u.path or '/'
if not path.endswith(('/', '.html')): path+='/'
root=Path(__file__).resolve().parent
items=json.loads((root/'data.js').read_text(encoding='utf-8').removeprefix('const ITEMS = ').rstrip().removesuffix(';'))
out=root/'QR';out.mkdir(exist_ok=True)
for item in items:
 url=urlunsplit((u.scheme,u.netloc,path,urlencode({'item':item['id']}),''));qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=10,border=4);qr.add_data(url);qr.make(fit=True);im=qr.make_image(fill_color='black',back_color='white').convert('RGB');im.save(out/f"QR-{item['id']}.png");print(item['id'],url)
