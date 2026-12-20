from pathlib import Path
from PIL import Image, ImageFilter, ImageDraw
p=Path(r'D:\Projects\business-os\projects\banquet-static\output\business-card')
front=Image.open(p/'qa-1.png').convert('RGBA')
back=Image.open(p/'qa-2.png').convert('RGBA')
pad=48; gap=42; shadow_blur=18; shadow_offset=12
w=front.width+pad*2; h=front.height+back.height+pad*2+gap
bg=Image.new('RGBA',(w,h),(135,125,117,255))
for im,y in [(front,pad),(back,pad+front.height+gap)]:
 sh=Image.new('RGBA',im.size,(35,25,18,145)).filter(ImageFilter.GaussianBlur(shadow_blur))
 bg.alpha_composite(sh,(pad+shadow_offset,y+shadow_offset))
 bg.alpha_composite(im,(pad,y))
bg.convert('RGB').save(p/'shyama-utsav-hall-business-card-preview.png',quality=93)
print('Preview created:', (p/'shyama-utsav-hall-business-card-preview.png').stat().st_size)
