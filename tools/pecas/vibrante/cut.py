from rembg import remove,new_session
from PIL import Image
s=new_session('isnet-general-use')
for f in ['5740551','7131927','16823150','7035103']:
    im=Image.open(f'fotos/{f}.jpg').convert('RGB'); o=remove(im,session=s); o=o.crop(o.getbbox()); o.save(f'fotos/{f}_cut.png'); print(f,o.size)
