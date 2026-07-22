#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gs-plugin-template を複製した後、プラグインIDを一括で置き換えるスクリプト。

前提:
  1. gs-plugin-template フォルダを丸ごとコピーし、新しいフォルダ名にリネームしておく
     （例: gs-plugin-template -> gs-plugin-dba）
  2. そのコピーしたプロジェクトのルートで、このスクリプトを実行する

使い方:
  python3 tools/rename_plugin.py <新しいplugin_id> [--eclipse-project-name <Eclipseプロジェクト名>]

例:
  python3 tools/rename_plugin.py dba --eclipse-project-name gs-plugin-dba

注意:
  - plugin_id は半角英数字10文字以内（GroupSessionの制約）
  - 実行後、Eclipse上でプロジェクトをリフレッシュ（F5）してください
  - build.properties が既に存在する場合は plugin.id の値だけ書き換えます
    （存在しなければ build.properties.sample を見てご自身で作成してください）
"""

import argparse
import re
import shutil
import sys
from pathlib import Path

OLD_ID = "myplugin"
OLD_CLASS_PREFIX = "Myplugin"


def validate_plugin_id(plugin_id: str) -> None:
    if not re.fullmatch(r"[A-Za-z0-9]{1,10}", plugin_id):
        print(f"[ERROR] plugin_id は半角英数字10文字以内にしてください: {plugin_id!r}")
        sys.exit(1)


def class_prefix(plugin_id: str) -> str:
    return plugin_id[0].upper() + plugin_id[1:]


def replace_in_file(path: Path, replacements: list) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        # gifなどバイナリはスキップ
        return
    original = text
    for old, new in replacements:
        text = text.replace(old, new)
    if text != original:
        path.write_text(text, encoding="utf-8")
        print(f"  updated: {path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("plugin_id", help="新しいプラグインID（半角英数字10文字以内）")
    parser.add_argument("--eclipse-project-name", default=None,
                         help="このEclipseプロジェクトの新しい名前（.project の <name> を書き換えます）")
    args = parser.parse_args()

    new_id = args.plugin_id
    validate_plugin_id(new_id)
    new_prefix = class_prefix(new_id)

    root = Path(__file__).resolve().parent.parent

    replacements = [
        (OLD_ID, new_id),
        (OLD_CLASS_PREFIX, new_prefix),
    ]

    print(f"[INFO] plugin_id: {OLD_ID} -> {new_id}")
    print(f"[INFO] class prefix: {OLD_CLASS_PREFIX} -> {new_prefix}")

    # 1) テキスト置換対象ファイル
    target_globs = [
        "build.xml",
        "build.properties",
        "build.properties.sample",
        "conf/*.xml",
        "conf/*.dist-template",
        "jsp/*.jsp",
        "src/**/*.java",
        "webcontent/css/*.css",
        "webcontent/js/*.js",
    ]
    for pattern in target_globs:
        for path in root.glob(pattern):
            if path.is_file():
                replace_in_file(path, replacements)

    # 2) .project の <name> タグ
    if args.eclipse_project_name:
        proj_file = root / ".project"
        if proj_file.exists():
            text = proj_file.read_text(encoding="utf-8")
            text = re.sub(r"<name>.*?</name>", f"<name>{args.eclipse_project_name}</name>", text, count=1)
            proj_file.write_text(text, encoding="utf-8")
            print(f"  updated: {proj_file} (project name -> {args.eclipse_project_name})")

    # 3) src配下のパッケージフォルダ名を変更
    old_pkg_dir = root / "src" / "jp" / "groupsession" / "v2" / OLD_ID
    new_pkg_dir = root / "src" / "jp" / "groupsession" / "v2" / new_id
    if old_pkg_dir.exists():
        shutil.move(str(old_pkg_dir), str(new_pkg_dir))
        print(f"  moved: {old_pkg_dir} -> {new_pkg_dir}")
        # クラスファイル名も変更
        for f in new_pkg_dir.glob(f"{OLD_CLASS_PREFIX}*.java"):
            new_name = f.name.replace(OLD_CLASS_PREFIX, new_prefix)
            f.rename(f.parent / new_name)
            print(f"  renamed: {f.name} -> {new_name}")

    # 4) jspファイル名を変更
    old_jsp = root / "jsp" / f"{OLD_ID}.jsp"
    if old_jsp.exists():
        new_jsp = root / "jsp" / f"{new_id}.jsp"
        old_jsp.rename(new_jsp)
        print(f"  renamed: {old_jsp.name} -> {new_jsp.name}")

    # 5) css/jsファイル名を変更
    old_css = root / "webcontent" / "css" / f"{OLD_ID}.css"
    if old_css.exists():
        old_css.rename(old_css.parent / f"{new_id}.css")
    old_js = root / "webcontent" / "js" / f"{OLD_ID}.js"
    if old_js.exists():
        old_js.rename(old_js.parent / f"{new_id}.js")

    print("\n[DONE] 置換が完了しました。Eclipseでプロジェクトをリフレッシュ(F5)してください。")
    print("       build.properties を作成/更新し、gsession.dir 等を確認してください。")


if __name__ == "__main__":
    main()
