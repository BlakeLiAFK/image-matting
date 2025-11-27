# -*- mode: python ; coding: utf-8 -*-
# CI build spec file for macOS

import os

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
    optimize=0,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='MacImageMatting',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = BUNDLE(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='小宾AI抠图.app',
    icon='assets/icon.icns',
    bundle_identifier="com.example.image-matting",
)
