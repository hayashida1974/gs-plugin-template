#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gs-plugin-template を複製した後、プラグインID・パッケージコード・
Eclipseプロジェクト名を一括で置き換えるスクリプト。

前提:
  1. gs-plugin-template フォルダを丸ごとコピーし、新しいフォルダ名にリネームしておく
     （例: gs-plugin-template -> gs-plugin-dba）
  2. コピーしたプロジェクトのルートで、このスクリプトを実行する

使い方:
  python3 tools/rename_plugin.py <plugin_id> <plugin_code> [--eclipse-project-name <name>]

例:
  python3 tools/rename_plugin.py dba dba --eclipse-project-name gs-plugin-dba

引数:
  plugin_id    … WEB-INF/plugin/<id> やURL、plugin.xmlの<id>になる値（半角英数字10文字以内）
  plugin_code  … Javaパッケージ名・クラス名接頭辞（plugin.xmlの<short-id>）になる略称
                 （半角英字推奨、3文字程度）

置き換え対象:
  - plugin-id  … トップレベル "plugin-id/" フォルダ、"WEB-INF/plugin/plugin-id/" フォルダ、
                 plugin.xmlの<id>、各種URL・pathの文字列
  - tpl        … Javaパッケージ名（jp.groupsession.v2.tpl.*）、
                 form-bean名の接頭辞（tplMainListForm等）、plugin.xmlの<short-id>
  - gs-plugin-template … .project の<name>、build.xmlの<project name>、.launchファイル

注意:
  - build.properties は対象外です（別途、plugin.id / plugin.code / gsession.dir 等を
    設定してください。.gitignore対象なので、build.properties.sample を参照してください）
  - 実行後、Eclipse上でプロジェクトをリフレッシュ（F5）してください
"""

import argparse
import re
import sys
from pathlib import Path

OLD_ID = "plugin-id"
OLD_CODE = "tpl"
OLD_PROJECT_NAME = "gs-plugin-template"


def validate_token(value: str, label: str, max_len: int = 10) -> None:
    if not re.fullmatch(rf"[A-Za-z0-9]{{1,{max_len}}}", value):
        print(f"[ERROR] {label} は半角英数字{max_len}文字以内にしてください: {value!r}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("plugin_id", help="新しいプラグインID（半角英数字10文字以内）")
    parser.add_argument("plugin_code", help="Javaパッケージ用の略称（半角英字、3文字程度推奨）")
    parser.add_argument("--eclipse-project-name", default=None,
                         help="このEclipseプロジェクトの新しい名前（.project, .launch, build.xmlに反映）")
    args = parser.parse_args()

    new_id = args.plugin_id
    new_code = args.plugin_code
    validate_token(new_id, "plugin_id")
    validate_token(new_code, "plugin_code")

    root = Path(__file__).resolve().parent.parent
    project_name = args.eclipse_project_name or OLD_PROJECT_NAME

    print(f"[INFO] plugin_id  : {OLD_ID} -> {new_id}")
    print(f"[INFO] plugin_code: {OLD_CODE} -> {new_code}")
    if args.eclipse_project_name:
        print(f"[INFO] project    : {OLD_PROJECT_NAME} -> {project_name}")

    def apply_text_replacements(text: str) -> str:
        # 1) plugin.xml の <short-id>
        text = text.replace(f"<short-id>{OLD_CODE}</short-id>",
                             f"<short-id>{new_code}</short-id>")
        # 2) パッケージ修飾（jp.groupsession.v2.tpl -> jp.groupsession.v2.<code>）
        text = re.sub(rf"jp\.groupsession\.v2\.{re.escape(OLD_CODE)}\b",
                       f"jp.groupsession.v2.{new_code}", text)
        # 3) キャメルケース接頭辞（tplMainListForm -> <code>MainListForm）
        text = re.sub(rf"\b{re.escape(OLD_CODE)}(?=[A-Z])", new_code, text)
        # 4) プラグインID（フォルダ名・URL・plugin.xmlのid等のテキスト表記）
        text = text.replace(OLD_ID, new_id)
        # 5) Eclipseプロジェクト名
        if args.eclipse_project_name:
            text = text.replace(OLD_PROJECT_NAME, project_name)
        return text

    def replace_in_file(path: Path) -> None:
        # plugin.xml / struts_config.xml は Shift_JIS(cp932) で保存されているため、
        # UTF-8 -> Shift_JIS の順で試す
        text = None
        encoding_used = None
        for enc in ("utf-8", "cp932"):
            try:
                text = path.read_text(encoding=enc)
                encoding_used = enc
                break
            except UnicodeDecodeError:
                continue
            except IsADirectoryError:
                return
        if text is None:
            print(f"  [WARN] skipped (decode failed): {path.relative_to(root)}")
            return
        new_text = apply_text_replacements(text)
        if new_text != text:
            path.write_text(new_text, encoding=encoding_used)
            print(f"  updated: {path.relative_to(root)} ({encoding_used})")

    # --- 1) テキスト置換（フォルダ移動前に、旧パスのまま実施） ---
    target_globs = [
        ".project",
        "build.xml",
        "*.launch",
        f"{OLD_ID}/**/*",
        f"WEB-INF/plugin/{OLD_ID}/**/*",
    ]
    seen = set()
    for pattern in target_globs:
        for path in root.glob(pattern):
            if path.is_file() and path not in seen:
                seen.add(path)
                replace_in_file(path)

    # --- 2) src配下のJavaパッケージフォルダ名を変更（tpl -> <code>） ---
    old_pkg_dir = (root / "WEB-INF" / "plugin" / OLD_ID / "src"
                   / "jp" / "groupsession" / "v2" / OLD_CODE)
    new_pkg_dir = old_pkg_dir.parent / new_code
    if old_pkg_dir.exists():
        old_pkg_dir.rename(new_pkg_dir)
        print(f"  moved: {old_pkg_dir.relative_to(root)} -> {new_pkg_dir.relative_to(root)}")

    # --- 3) WEB-INF/plugin/<id> フォルダ名を変更 ---
    old_plugin_dir = root / "WEB-INF" / "plugin" / OLD_ID
    new_plugin_dir = root / "WEB-INF" / "plugin" / new_id
    if old_plugin_dir.exists():
        old_plugin_dir.rename(new_plugin_dir)
        print(f"  moved: {old_plugin_dir.relative_to(root)} -> {new_plugin_dir.relative_to(root)}")

    # --- 4) トップレベル <id> フォルダ名を変更（css, js, images） ---
    old_top_dir = root / OLD_ID
    new_top_dir = root / new_id
    if old_top_dir.exists():
        old_top_dir.rename(new_top_dir)
        print(f"  moved: {old_top_dir.relative_to(root)} -> {new_top_dir.relative_to(root)}")

    # --- 5) .launch ファイル名の変更 ---
    if args.eclipse_project_name:
        for launch_file in root.glob("*.launch"):
            if OLD_PROJECT_NAME in launch_file.name:
                new_name = launch_file.name.replace(OLD_PROJECT_NAME, project_name)
                launch_file.rename(launch_file.parent / new_name)
                print(f"  renamed: {launch_file.name} -> {new_name}")

    print("\n[DONE] 置換が完了しました。Eclipseでプロジェクトをリフレッシュ(F5)してください。")
    print("       build.properties を作成/更新し、plugin.id / plugin.code / gsession.dir /"
          " tomcat.dir を設定してください。")


if __name__ == "__main__":
    main()
