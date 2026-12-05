"""Apply OmegaPs2Store branding after Flutter creates the GTK runner."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
cmake = ROOT / 'linux/CMakeLists.txt'
text, count = re.subn(r'set\(BINARY_NAME\s+[^)]+\)', 'set(BINARY_NAME "OmegaPs2Store")', cmake.read_text(encoding='utf-8'))
if count != 1:
    raise SystemExit('Linux: BINARY_NAME nao encontrado ou duplicado.')
cmake.write_text(text, encoding='utf-8')
p = ROOT / 'linux/runner/my_application.cc'
s = p.read_text(encoding='utf-8')
s, count = re.subn(r'((?:gtk_window_set_title|gtk_header_bar_set_title)\([^,]+,\s*)"(?:ps2_store|OmegaPs2Store)"', r'\1"OmegaPs2Store"', s)
if not count:
    raise SystemExit('Linux: titulo da janela nao encontrado.')
# Put icon code after the window is created, before either header-bar branch.
if 'OmegaPs2Store: window icon' not in s:
    m = re.search(r'GtkWindow\s*\*\s*window\s*=\s*GTK_WINDOW\(gtk_application_window_new\([^;]+;', s)
    if not m:
        raise SystemExit('Linux: criacao da janela GTK nao encontrada.')
    insert = '''
  // OmegaPs2Store: window icon
  gchar *exe_path = g_file_read_link("/proc/self/exe", NULL);
  if (exe_path != NULL) {
    gchar *exe_dir = g_path_get_dirname(exe_path);
    gchar *icon_path = g_build_filename(exe_dir, "ps2-store.png", NULL);
    gtk_window_set_icon_from_file(window, icon_path, NULL);
    g_free(icon_path);
    g_free(exe_dir);
    g_free(exe_path);
  }
'''
    s = s[:m.end()] + insert + s[m.end():]
p.write_text(s, encoding='utf-8')
print('Linux: nome e icone aplicados.')
