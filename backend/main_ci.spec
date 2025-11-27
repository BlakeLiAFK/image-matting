# -*- mode: python ; coding: utf-8 -*-
# CI build spec file for Windows

import os
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--debug", action="store_true")
options = parser.parse_args()

block_cipher = None

# Get tinify path from environment variable (set by CI)
tinify_path = os.environ.get('TINIFY_PATH', '')
if not tinify_path:
    # Fallback: try to find it dynamically
    try:
        import tinify
        tinify_path = os.path.dirname(tinify.__file__)
    except ImportError:
        raise RuntimeError("Cannot find tinify package. Set TINIFY_PATH environment variable.")

print(f"Using tinify path: {tinify_path}")

# Analysis step to collect files and dependencies
a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    datas=[
       ('./web', 'web'),
       ('./hub_model', 'hub_model'),
       ('./assets', 'assets'),
       ('config.json', '.'),
       (tinify_path, 'tinify')
    ],
    hiddenimports=['api', 'conf', 'hub_model', 'utilities', 'loguru'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="ImageMatting",
    debug=options.debug,
    bootloader_ignore_signals=False,
    strip=False,
    upx=not options.debug,
    console=options.debug,
    disable_windowed_traceback=not options.debug,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon="assets/icon.ico",
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=not options.debug,
    upx_exclude=[],
    name="小宾AI抠图_debug" if options.debug else "小宾AI抠图",
)
