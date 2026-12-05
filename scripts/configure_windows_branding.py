"""Apply OmegaPs2Store branding after Flutter creates the Windows runner."""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
NAME = 'OmegaPs2Store'
runner = ROOT / 'windows/runner'
shutil.copyfile(ROOT / 'assets/icons/ps2_store_icon.ico', runner / 'resources/app_icon.ico')
cmake = ROOT / 'windows/CMakeLists.txt'
text, count = re.subn(r'set\(BINARY_NAME\s+[^)]+\)', f'set(BINARY_NAME "{NAME}")', cmake.read_text(encoding='utf-8'))
if count != 1:
    raise SystemExit('Windows: BINARY_NAME nao encontrado ou duplicado.')
cmake.write_text(text, encoding='utf-8')
main = runner / 'main.cpp'
text, count = re.subn(r'L"(?:ps2_store|OmegaPs2Store)"', f'L"{NAME}"', main.read_text(encoding='utf-8'))
if not count:
    raise SystemExit('Windows: titulo da janela nao encontrado.')
main.write_text(text, encoding='utf-8')
resource = runner / 'Runner.rc'
text = resource.read_text(encoding='utf-8-sig')
for field, value in [('FileDescription', NAME), ('InternalName', NAME), ('OriginalFilename', NAME + '.exe'), ('ProductName', NAME)]:
    text, count = re.subn(r'(VALUE\s+"' + field + r'"\s*,\s*")[^"]*(")', lambda m: m[1] + value + (r"\0" if m[0][:-1].endswith(r"\0") else "") + m[2], text)
    if count != 1:
        raise SystemExit(f'Windows: recurso {field} nao encontrado ou duplicado.')
if 'app_icon.ico' not in text:
    raise SystemExit('Windows: recurso de icone nao encontrado.')
resource.write_text(text, encoding='utf-8')
print('Windows: nome, metadados e icone aplicados.')
