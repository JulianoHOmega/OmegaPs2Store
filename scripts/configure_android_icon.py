from pathlib import Path
from PIL import Image

source = Image.open('assets/icons/ps2_store_icon.png').convert('RGBA')
res = Path('android/app/src/main/res')
for density, size in [('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)]:
    dest = res / ('mipmap-' + density)
    dest.mkdir(parents=True, exist_ok=True)
    icon = source.resize((size,size),Image.Resampling.LANCZOS)
    icon.save(dest / 'ic_launcher.png')
    # Alguns launchers ou modelos usam um recurso separado para o icone redondo.
    icon.save(dest / 'ic_launcher_round.png')
# Ensure an adaptive icon uses our image rather than the default Flutter foreground.
for folder in (res / 'mipmap-anydpi-v26', res / 'mipmap-anydpi'):
    if folder.exists():
        for xml in folder.glob('ic_launcher*.xml'):
            xml.unlink()
print('Icones Android instalados.')

# Keep the Gradle application ID unchanged so the app can be updated in place.
import re
manifest = Path('android/app/src/main/AndroidManifest.xml')
xml = manifest.read_text(encoding='utf-8')
xml, count = re.subn(r'(<application\b[^>]*?\bandroid:label\s*=\s*)"[^"]*"', r'\1"OmegaPs2Store"', xml, count=1, flags=re.DOTALL)
if count != 1:
    raise SystemExit('Android: nome do aplicativo nao encontrado.')
manifest.write_text(xml, encoding='utf-8')
print('Android: nome OmegaPs2Store aplicado.')
