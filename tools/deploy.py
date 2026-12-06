"""One-shot staging + pck packing + deploy for CalyrexMod.

Steps:
  1. regenerate .tres from .png (tools/gen_tres.py)
  2. stage assets/ into build/pck_root/CalyrexMod with game-path simulation
     (energy icon, card frame material, potion atlas)
  3. pack build/CalyrexMod.pck (tools/make_pck.py)
  4. copy dll + pck to the game's mods folder

Run:
  python tools/deploy.py                 # full build + deploy to game mods
  python tools/deploy.py --stage-only    # build/stage/pck only, never touches the game dir
  python tools/deploy.py --no-deploy     # alias of --stage-only
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME_MODS = r"D:\SteamLibrary\steamapps\common\Slay the Spire 2\mods\CalyrexMod"


def run(cmd: str) -> None:
    print(f">> {cmd}")
    r = subprocess.run(cmd, shell=True, cwd=ROOT)
    if r.returncode != 0:
        sys.exit(f"command failed: {cmd}")


def stage() -> None:
    root = os.path.join(ROOT, "build", "pck_root", "CalyrexMod")
    shutil.rmtree(os.path.join(ROOT, "build", "pck_root"), ignore_errors=True)

    # localization
    for lang in ["eng", "zhs"]:
        dst = os.path.join(root, "localization", lang)
        src = os.path.join(ROOT, "assets", "localization", lang)
        os.makedirs(dst, exist_ok=True)
        for f in os.listdir(src):
            shutil.copy(os.path.join(src, f), os.path.join(dst, f))

    # scenes
    dst = os.path.join(root, "scenes")
    os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, "assets", "scenes")):
        if f.endswith(".tscn"):
            shutil.copy(os.path.join(ROOT, "assets", "scenes", f), os.path.join(dst, f))

    # icons (includes scene_images/ subfolder -> becomes icons/scene_images/)
    dst = os.path.join(root, "icons")
    os.makedirs(dst, exist_ok=True)
    for item in os.listdir(os.path.join(ROOT, "assets", "icons")):
        src = os.path.join(ROOT, "assets", "icons", item)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dst, item))
        else:
            shutil.copy(src, os.path.join(dst, item))
    # scene_images lives under assets/scene_images -> stage to icons/scene_images
    src = os.path.join(ROOT, "assets", "scene_images")
    if os.path.isdir(src):
        shutil.copytree(src, os.path.join(dst, "scene_images"))

    # monster visuals -> res://CalyrexMod/monsters/
    dstm = os.path.join(root, "monsters")
    os.makedirs(dstm, exist_ok=True)
    srcm = os.path.join(ROOT, "assets", "monsters")
    if os.path.isdir(srcm):
        for f in os.listdir(srcm):
            shutil.copy(os.path.join(srcm, f), os.path.join(dstm, f))

    # bgm (raw pcm) -> res://CalyrexMod/audio/
    dsta = os.path.join(root, "audio")
    os.makedirs(dsta, exist_ok=True)
    srca = os.path.join(ROOT, "assets", "audio")
    if os.path.isdir(srca):
        for f in os.listdir(srca):
            shutil.copy(os.path.join(srca, f), os.path.join(dsta, f))

    # simulated game paths (energy icon, card frame, potion atlas) - pck root level
    pck_base = os.path.join(ROOT, "build", "pck_root")
    dst2 = os.path.join(pck_base, "images", "atlases", "ui_atlas.sprites", "card")
    os.makedirs(dst2, exist_ok=True)
    shutil.copy(os.path.join(ROOT, "assets", "icons", "energy_calyrex.tres"), os.path.join(dst2, "energy_calyrex.tres"))

    dst3 = os.path.join(pck_base, "materials", "cards", "frames")
    os.makedirs(dst3, exist_ok=True)
    shutil.copy(os.path.join(ROOT, "assets", "icons", "card_frame_calyrex_mat.tres"),
                os.path.join(dst3, "card_frame_calyrex_mat.tres"))

    # 能量费图标（[img] BBCode 走 res://images/packed/sprite_fonts/）
    dst_sf = os.path.join(pck_base, "images", "packed", "sprite_fonts")
    os.makedirs(dst_sf, exist_ok=True)
    shutil.copy(os.path.join(ROOT, "assets", "icons", "energy_icon_24.png"), os.path.join(dst_sf, "calyrex_energy_icon.png"))
    shutil.copy(os.path.join(ROOT, "assets", "icons", "energy_icon_24.png"), os.path.join(dst_sf, "colorless_energy_icon.png"))

    dst4 = os.path.join(pck_base, "images", "atlases", "potion_atlas.sprites")
    os.makedirs(dst4, exist_ok=True)
    for pn in ["figy_berry", "gray_carrot", "defense_boost", "galarian_spice", "victors_curry"]:
        shutil.copy(os.path.join(ROOT, "assets", "icons", "potions", f"{pn}.tres"),
                    os.path.join(dst4, f"{pn}.tres"))
    print("staged OK")


def main(stage_only: bool = False) -> None:
    run("python tools/gen_tres.py")
    stage()
    run("python tools/make_pck.py")
    if stage_only:
        print("STAGE-ONLY: build/CalyrexMod.pck updated, game mods directory untouched")
        return
    os.makedirs(GAME_MODS, exist_ok=True)
    # dll: 最新构建在 bin/Release/net9.0（build/ 只是旧产物目录）
    dll = os.path.join(ROOT, "bin", "Release", "net9.0", "CalyrexMod.dll")
    if not os.path.exists(dll):
        dll = os.path.join(ROOT, "build", "CalyrexMod.dll")
    shutil.copy(dll, GAME_MODS)
    shutil.copy(os.path.join(ROOT, "build", "CalyrexMod.pck"), GAME_MODS)
    shutil.copy(os.path.join(ROOT, "CalyrexMod.json"), GAME_MODS)
    print("DEPLOYED to", GAME_MODS)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Build/stage CalyrexMod resources and pack the pck.")
    parser.add_argument(
        "--stage-only",
        "--no-deploy",
        dest="stage_only",
        action="store_true",
        help="only gen_tres + stage + make_pck; never copy anything into the game's mods directory",
    )
    args = parser.parse_args()
    main(stage_only=args.stage_only)
