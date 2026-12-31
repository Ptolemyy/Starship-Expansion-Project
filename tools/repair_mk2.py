"""Usage: python repair_mk2.py <KSP directory>. Never replaces existing textures."""
import argparse, re, shutil
from pathlib import Path
if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('ksp', type=Path)
    root = args.parse_args().ksp / 'GameData/StarshipExpansionProject/Assets'
    if not (root/'MK2').is_dir() or not (root/'MK3').is_dir():
        args.error('Install Starship Expansion Project 3.3.2 first')
    for model in (root/'MK2').glob('*.mu'):
        for tex in set(re.findall(rb'SEP_2[45]_MK3_\w{3,}', model.read_bytes())):
            filename = tex.decode('ascii') + '.dds'
            original = root/'MK3'/filename
            target = root/'MK2'/filename
            if original.is_file() and not target.exists():
                shutil.copyfile(original, target)
                print(filename)

