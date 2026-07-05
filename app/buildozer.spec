[app]
title = DiagnóstICA Maracujá
package.name = diagnostica_maracuja
package.domain = br.edu.diagnostica

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,db,sql,ttf

version = 1.0.0

requirements = python3,kivy==2.3.0,kivymd==2.0.1,httpx,reportlab,pillow,plyer,certifi,urllib3

# Orientação vertical
orientation = portrait

# Ícone e splash (coloque os arquivos em assets/)
# icon.filename = %(source.dir)s/assets/icons/icon.png
# presplash.filename = %(source.dir)s/assets/icons/splash.png

# Permissões Android
android.permissions = INTERNET,CAMERA,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

# SDK Android
android.minapi = 26
android.ndk = 25b
android.sdk = 34
android.ndk_api = 26

# Arquitetura
android.archs = arm64-v8a, armeabi-v7a

# Fullscreen
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1
