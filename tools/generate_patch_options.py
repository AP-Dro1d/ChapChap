#!/usr/bin/env python3
"""Generates ChapChapPatchOptions.kt from the live extension registries.

Sources of truth:
  - extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/ui/FeatureRegistry.java
  - extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/filter/HiderRules.java
  - extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/Prefs.java

Every toggle and choice becomes a Morphe PatchOption on its owning top-level patch, with the same
stable preference key, title, description, default and choice values used at runtime. The patcher
writes chosen values as manifest meta-data defaults; the extension only applies them when no
explicit user value is saved.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEATURE_REGISTRY = ROOT / "extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/ui/FeatureRegistry.java"
HIDER_RULES = ROOT / "extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/filter/HiderRules.java"
PREFS = ROOT / "extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/Prefs.java"
PATCHES_LIST = ROOT / "patches-list.json"
OUT = ROOT / "patches/src/main/kotlin/fr/josselinonduty/snapchat/ChapChapPatchOptions.kt"

# Top-level patch ownership. A child setting belongs to its feature; everything else is a child of
# the SnapTweaks Menu patch. Keys are Prefs constant names.
OWNER_CONSTANTS = {
    "Deleted messages": [
        "KEEP_DELETED_MSGS", "RESTORE_DELETED_MSGS", "MSG_DELETED_PREFIX", "RESTORE_FROM_DB",
    ],
    "Hollowify ports": [
        "PREVENT_FORCED_LOGOUT", "BYPASS_MSG_ACTIONS", "UNSAVEABLE_MESSAGES", "HIDE_STREAK_RESTORE",
        "DISABLE_SNAP_MODE_RESTRICTIONS", "REMOVE_GROUPS_LOCKED", "UNLIMITED_SNAP_VIEW",
    ],
    "Disable ads": ["DISABLE_ADS", "BLOCK_ANALYTICS", "CHAT_AD_REQUEST_BLOCK"],
    "Privacy controls": [
        "HIDE_READS", "HIDE_SAVE_EVENTS", "HIDE_TYPING", "HIDE_PRESENCE",
        "HIDE_TYPING_LEGACY", "HIDE_TYPING_VALDI", "HIDE_READS_CHAT", "HIDE_READS_MEDIA",
        "HIDE_UPD_READ", "HIDE_UPD_RELEASE", "HIDE_UPD_SAVE", "HIDE_UPD_UNSAVE",
        "HIDE_UPD_SCREENSHOT", "HIDE_UPD_SCREENREC", "HIDE_UPD_REPLAY",
        "HIDE_CAPTURE_SCREENSHOT", "HIDE_CAPTURE_RECORD", "HIDE_PRESENCE_ENTER", "HIDE_PRESENCE_EXIT",
        "SECURE_WINDOW",
    ],
    "Extra features": [
        "DISABLE_CUSTOM_TABS", "DISABLE_GMS_DIALOGS", "DISABLE_MEMORIES_FEED",
        "DEFAULT_VOLUME_CONTROLS", "HIDE_ACTIVE_MUSIC", "MEO_BYPASS", "DISABLE_REPLAY_FF",
        "INFINITE_STORY_BOOST", "BYPASS_VIDEO_LENGTH", "PREVENT_FORCED_KEYBOARD", "DISABLE_TELECOM",
        "PREVENT_SEND", "NO_FRIEND_SCORE_DELAY",
    ],
    "Fake Snapscore": ["FAKE_SNAP_SCORE_ON", "FAKE_SNAPSTREAK_ON"],
    "Fake Traveler": ["SPOOFER_ENABLED", "TRAVEL_BOOT_RESUME"],
    "SnapVault auto-save": [
        "AUTO_SAVE_MEDIA", "VAULT_SAVE_IMAGES", "VAULT_SAVE_VIDEOS", "VAULT_SAVE_AUDIO", "VAULT_TOASTS",
    ],
    "Snapchat+ state spoof": ["SNAP_PLUS_ENTITLEMENT", "PLUS_FEATURES", "SNAPCHAT_PLUS_SPOOF"],
}
OWNER_ORDER = [
    "SnapTweaks Menu",
    "Deleted messages",
    "Hollowify ports",
    "Disable ads",
    "Privacy controls",
    "Extra features",
    "Fake Snapscore",
    "Snapchat+ state spoof",
    "Fake Traveler",
    "SnapVault auto-save",
]


def java_unescape(s: str) -> str:
    def repl(m):
        esc = m.group(1)
        if esc == "n":
            return "\n"
        if esc == "r":
            return "\r"
        if esc == "t":
            return "\t"
        if esc == '"':
            return '"'
        if esc == "\\":
            return "\\"
        if esc == "'":
            return "'"
        if esc.startswith("u"):
            return chr(int(esc[1:], 16))
        return esc
    return re.sub(r"\\(u[0-9a-fA-F]{4}|.)", repl, s)


def split_args(body: str) -> list[str]:
    args, cur, depth, in_str, esc = [], [], 0, False, False
    for ch in body:
        if in_str:
            cur.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
            cur.append(ch)
        elif ch in "([{":
            depth += 1
            cur.append(ch)
        elif ch in ")]}":
            depth -= 1
            cur.append(ch)
        elif ch == "," and depth == 0:
            args.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        args.append("".join(cur).strip())
    return args


def find_calls(src: str, names: tuple[str, ...]):
    """Yield (name, raw_args) for top-level calls to names(...) in Java source."""
    pattern = re.compile(r"(?<![\w.])(?<!void )(" + "|".join(names) + r")\s*\(")
    pos = 0
    while True:
        m = pattern.search(src, pos)
        if not m:
            break
        start = m.end()
        depth, i, in_str, esc = 1, start, False, False
        while i < len(src) and depth:
            ch = src[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
            else:
                if ch == '"':
                    in_str = True
                elif ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
            i += 1
        body = src[start:i - 1]
        yield m.group(1), body
        pos = i


def string_literal(expr: str) -> str:
    expr = expr.strip()
    if not (expr.startswith('"') and expr.endswith('"')):
        raise ValueError(f"Not a string literal: {expr!r}")
    return java_unescape(expr[1:-1])


def int_literal(expr: str) -> int:
    expr = expr.strip().replace("_", "")
    value = int(expr, 0)
    return value - (1 << 32) if value >= (1 << 31) else value


def parse_prefs():
    src = PREFS.read_text(encoding="utf-8")
    return dict(re.findall(r'public static final String (\w+)\s*=\s*"([^"]*)";', src))


def resolve_key(expr: str, prefs: dict[str, str], const_names: set[str]) -> str:
    expr = expr.strip()
    if expr.startswith("Prefs."):
        name = expr.split(".", 1)[1]
        if name not in prefs:
            raise ValueError(f"Unknown Prefs constant: {expr}")
        const_names.add(name)
        return prefs[name]
    return string_literal(expr)


def parse_feature_registry():
    src = FEATURE_REGISTRY.read_text(encoding="utf-8")
    prefs = parse_prefs()
    used_constants: set[str] = set()
    options = []
    counts = {"tog": 0, "choice": 0, "stealth": 0}
    for kind, body in find_calls(src, ("tog", "choice", "stealth")):
        counts[kind] += 1
        args = split_args(body)
        if kind == "stealth":
            continue
        if kind == "tog":
            if len(args) != 9:
                raise ValueError(f"tog call has {len(args)} args: {body[:160]}")
            fid, _cat, _icon, title, desc, _tag, key_expr, default_expr, _flag = args
            key = resolve_key(key_expr, prefs, used_constants)
            default = default_expr.strip() == "true"
            options.append({
                "prefKey": key,
                "title": string_literal(title),
                "description": string_literal(desc),
                "isChoice": False,
                "boolDefault": default,
                "intDefault": 0,
                "choiceValues": [],
            })
        else:  # choice
            if len(args) != 9:
                raise ValueError(f"choice call has {len(args)} args: {body[:160]}")
            fid, _cat, _icon, title, desc, key_expr, default_expr, labels_expr, values_expr = args
            key = resolve_key(key_expr, prefs, used_constants)
            default = int_literal(default_expr)
            labels = [java_unescape(m.group(1)) for m in re.finditer(r'"((?:[^"\\]|\\.)*)"', labels_expr)]
            values = [int_literal(tok) for tok in re.findall(r"-?0x[0-9a-fA-F]+|-?\d+", values_expr)]
            if len(labels) != len(values) or not labels:
                raise ValueError(f"choice labels/values mismatch for {fid}: {labels} {values}")
            options.append({
                "prefKey": key,
                "title": string_literal(title),
                "description": string_literal(desc),
                "isChoice": True,
                "boolDefault": False,
                "intDefault": default,
                "choiceValues": list(zip(labels, values)),
            })
    return options, used_constants, counts


def parse_hider_rules():
    src = HIDER_RULES.read_text(encoding="utf-8")
    options = []
    for kind, body in find_calls(src, ("exact", "prefix")):
        args = split_args(body)
        if len(args) != 4:
            raise ValueError(f"{kind} call has {len(args)} args: {body[:160]}")
        rid = string_literal(args[0])
        label = string_literal(args[1])
        title = string_literal(args[2])
        # Icon argument is ignored for patch options.
        quote = "\u201c" + label + "\u201d"
        desc = ("Hide " + quote + " labels") if kind == "prefix" else ("Hide " + quote)
        options.append({
            "prefKey": "hide_ui_" + rid,
            "title": title,
            "description": desc,
            "isChoice": False,
            "boolDefault": False,
            "intDefault": 0,
            "choiceValues": [],
        })
    return options


def kt_str(s: str) -> str:
    out = s.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$")
    out = out.replace("\r", "\\r").replace("\n", "\\n").replace("\t", "\\t")
    return '"' + out + '"'


def build_file():
    prefs = parse_prefs()
    features, used_constants, counts = parse_feature_registry()
    rules = parse_hider_rules()
    known_patch_names = {p["name"] for p in json.loads(PATCHES_LIST.read_text(encoding="utf-8"))["patches"]}
    # Map constants to runtime keys and verify ownership names exist as patches.
    owner_by_key: dict[str, str] = {}
    for owner, constants in OWNER_CONSTANTS.items():
        if owner not in known_patch_names:
            raise ValueError(f"Owner patch not found: {owner}")
        for const in constants:
            if const not in prefs:
                raise ValueError(f"Owner constant missing from Prefs: {const}")
            key = prefs[const]
            if key in owner_by_key:
                raise ValueError(f"Key owned twice: {key}")
            owner_by_key[key] = owner
    grouped: dict[str, list[dict]] = {name: [] for name in OWNER_ORDER}
    grouped["SnapTweaks Menu"] = []
    seen = set()
    for opt in features + rules:
        key = opt["prefKey"]
        if key in seen:
            raise ValueError(f"Duplicate option key: {key}")
        seen.add(key)
        owner = owner_by_key.get(key, "SnapTweaks Menu")
        grouped.setdefault(owner, []).append(opt)
    # Every constant in OWNER_CONSTANTS should correspond to an actual FeatureRegistry key.
    feature_keys = {o["prefKey"] for o in features}
    for const in used_constants:
        if const in {c for cs in OWNER_CONSTANTS.values() for c in cs} and prefs.get(const) not in feature_keys:
            raise ValueError(f"Owner constant not present in FeatureRegistry: {const}")
    expected_total = len(features) + len(rules)
    if expected_total != 409:
        raise ValueError(f"Expected 409 registry options (153 toggles + 12 choices + 244 rules), got {expected_total} (counts={counts})")

    lines = [
        "// Auto-generated by tools/generate_patch_options.py from FeatureRegistry.java, HiderRules.java and Prefs.java.",
        "// Do not edit by hand; run `python tools/generate_patch_options.py` and rebuild.",
        "package fr.josselinonduty.snapchat",
        "",
        "import app.morphe.patcher.patch.Option",
        "import app.morphe.patcher.patch.PatchBuilder",
        "import app.morphe.patcher.patch.booleanOption",
        "import app.morphe.patcher.patch.resourceXml",
        "import app.morphe.patcher.patch.stringOption",
        "",
        "internal data class RegistryOptionSpec(",
        "    val prefKey: String,",
        "    val title: String,",
        "    val description: String,",
        "    val isChoice: Boolean = false,",
        "    val boolDefault: Boolean = false,",
        "    val intDefault: Int = 0,",
        "    val choiceValues: Map<String, String> = emptyMap(),",
        ")",
        "",
        "internal val CHAPCHAP_PATCH_OPTIONS: Map<String, List<RegistryOptionSpec>> = mapOf(",
    ]
    for owner in OWNER_ORDER:
        opts = grouped.get(owner, [])
        if not opts:
            continue
        lines.append(f"    {kt_str(owner)} to listOf(")
        for opt in opts:
            fields = [
                f"prefKey = {kt_str(opt['prefKey'])}",
                f"title = {kt_str(opt['title'])}",
                f"description = {kt_str(opt['description'])}",
            ]
            if opt["isChoice"]:
                fields += ["isChoice = true", f"intDefault = {opt['intDefault']}"]
                pairs = ", ".join(f"{kt_str(lbl)} to {kt_str(str(val))}" for lbl, val in opt["choiceValues"])
                fields.append(f"choiceValues = mapOf({pairs})")
            else:
                fields.append(f"boolDefault = {'true' if opt['boolDefault'] else 'false'}")
            lines.append("        RegistryOptionSpec(" + ", ".join(fields) + "),")
        lines.append("    ),")
    lines += [
        ")",
        "",
        "internal fun PatchBuilder<*>.registerRegistryOptions(patchName: String): List<Pair<RegistryOptionSpec, Option<*>>> =",
        "    CHAPCHAP_PATCH_OPTIONS[patchName].orEmpty().map { spec ->",
        "        val option: Option<*> = if (spec.isChoice) {",
        "            stringOption(",
        "                key = spec.prefKey,",
        "                default = spec.intDefault.toString(),",
        "                values = spec.choiceValues,",
        "                title = spec.title,",
        "                description = spec.description,",
        "            )",
        "        } else {",
        "            booleanOption(",
        "                key = spec.prefKey,",
        "                default = spec.boolDefault,",
        "                title = spec.title,",
        "                description = spec.description,",
        "            )",
        "        }",
        "        spec to option",
        "    }",
        "",
        "internal fun writeRegistryOptionDefaults(registered: List<Pair<RegistryOptionSpec, Option<*>>>) {",
        "    if (registered.isEmpty()) return",
        "    resourceXml(\"AndroidManifest.xml\").use { manifest ->",
        "        val app = manifest.elements(\"application\").first()",
        "        for ((spec, option) in registered) {",
        "            val value = option.value",
        "            val manifestValue = if (spec.isChoice) {",
        "                value?.toString() ?: spec.intDefault.toString()",
        "            } else {",
        "                ((value as? Boolean) ?: spec.boolDefault).toString()",
        "            }",
        "            val flag = META_PREFIX + \"opt.\" + spec.prefKey",
        "            val existing = app.children(\"meta-data\").firstOrNull { it.attribute(\"android:name\") == flag }",
        "            if (existing != null) {",
        "                existing.setAttribute(\"android:value\", manifestValue)",
        "            } else {",
        "                app.appendChild(\"meta-data\") {",
        "                    setAttribute(\"android:name\", flag)",
        "                    setAttribute(\"android:value\", manifestValue)",
        "                }",
        "            }",
        "        }",
        "    }",
        "}",
        "",
    ]
    return "\n".join(lines), grouped, counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if generated file is stale")
    args = ap.parse_args()
    content, grouped, counts = build_file()
    if args.check:
        existing = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if existing != content:
            print("ChapChapPatchOptions.kt is stale; run python tools/generate_patch_options.py")
            sys.exit(1)
        print("ChapChapPatchOptions.kt is up to date")
        return
    OUT.write_text(content, encoding="utf-8", newline="\n")
    total = sum(len(v) for v in grouped.values())
    print(f"Wrote {OUT.relative_to(ROOT)} with {total} options across {sum(1 for v in grouped.values() if v)} patches")
    for owner in OWNER_ORDER:
        if grouped.get(owner):
            print(f"  {owner}: {len(grouped[owner])} options")
    print(f"Parsed FeatureRegistry calls: {counts}; HiderRules: {len(grouped['SnapTweaks Menu'])}+")


if __name__ == "__main__":
    main()
