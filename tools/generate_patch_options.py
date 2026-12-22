#!/usr/bin/env python3
"""Generates consolidated selectable Morphe Patches for the ChapChap registry.

semantic-release's `generatePatchesList` task loads every `Patch` object from the compiled
`.mpp` (via `loadPatchesFromJar`), then `generate_patches_readme.py` writes README.md/PATCHES.md
from that JSON. Options nested on one patch do not become separate patch rows, so this generator
consolidates the 418 registry options into 16 category patches:
  - 8 FeatureRegistry category packs (404 boolean + 14 choice options; each option keeps its
    own title, description and default);
  - 8 UI-label hide-rule packs covering all 244 HiderRules options (all default off).

Patch execute writes every option's chosen default to AndroidManifest meta-data
`fr.josselinonduty.snapchat.opt.<prefKey>`. Prefs.java applies it only when no explicit saved user
value exists; if a managed option has no manifest default, the effective default is off. It also
emits PatchManagedPrefs.java for the 404 managed boolean keys.

Sources of truth:
  - extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/ui/FeatureRegistry.java
  - extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/filter/HiderRules.java
  - extensions/snapchat/src/main/java/fr/josselinonduty/snapchat/Prefs.java
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXT_JAVA = ROOT / "extensions/snapchat/src/main/java/fr/josselinonduty/snapchat"
FEATURE_REGISTRY = EXT_JAVA / "ui/FeatureRegistry.java"
HIDER_RULES = EXT_JAVA / "filter/HiderRules.java"
PREFS = EXT_JAVA / "Prefs.java"
OUT_PATCHES = ROOT / "patches/src/main/kotlin/fr/josselinonduty/snapchat/ChapChapFeaturePatches.kt"
OUT_MANAGED = EXT_JAVA / "PatchManagedPrefs.java"

# Existing structural patches generated before feature patches; used to avoid duplicate names.
STRUCTURAL_PATCH_NAMES = {
    "ChapChap Valdi host routing", "ChapChap branding", "Deleted messages", "Disable SSL pinning",
    "Disable ads", "Disable location", "Extra features", "Fake Snapscore", "Fake Traveler",
    "GMS support", "Hollowify ports", "Privacy controls", "Remove Games tab", "Remove Map tab",
    "Remove Spotlight tab", "Remove Stories tab", "Show disclaimer", "SnapTweaks Menu",
    "SnapVault auto-save", "Snapchat+ state spoof", "Spoof Snapchat signature",
}

# Hook-owner patch that must be applied for a feature patch's setting to have an implementation.
OWNER_VARS = {
    "SnapTweaks Menu": "snapTweaksCorePatch",
    "Deleted messages": "deletedMessagesPatch",
    "Hollowify ports": "hollowifyPortsPatch",
    "Disable ads": "disableAdsPatch",
    "Privacy controls": "privacyControlsPatch",
    "Extra features": "extraFeaturesPatch",
    "Fake Snapscore": "fakeSnapScorePatch",
    "Snapchat+ state spoof": "plusSpoofPatch",
    "Fake Traveler": "fakeTravelerPatch",
    "SnapVault auto-save": "mediaVaultPatch",
}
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
        yield m.group(1), src[start:i - 1]
        pos = i


def string_literal(expr: str) -> str:
    expr = expr.strip()
    if not (expr.startswith('"') and expr.endswith('"')):
        raise ValueError(f"Not a string literal: {expr!r}")
    return java_unescape(expr[1:-1])


def int_literal(expr: str) -> int:
    value = int(expr.strip().replace("_", ""), 0)
    return value - (1 << 32) if value >= (1 << 31) else value


def parse_prefs():
    src = PREFS.read_text(encoding="utf-8")
    return dict(re.findall(r'public static final String (\w+)\s*=\s*"([^"]*)";', src))


def resolve_key(expr: str, prefs: dict[str, str]) -> str:
    expr = expr.strip()
    if expr.startswith("Prefs."):
        name = expr.split(".", 1)[1]
        if name not in prefs:
            raise ValueError(f"Unknown Prefs constant: {expr}")
        return prefs[name]
    return string_literal(expr)


def parse_feature_registry():
    src = FEATURE_REGISTRY.read_text(encoding="utf-8")
    prefs = parse_prefs()
    cat_vars = dict(re.findall(r'String\s+([A-Z])\s*=\s*"([a-z]+)";', src))
    cat_titles = {}
    for kind, body in find_calls(src, ("cat",)):
        cargs = split_args(body)
        if len(cargs) >= 4:
            try:
                cat_titles[string_literal(cargs[0])] = (string_literal(cargs[2]), string_literal(cargs[3]))
            except ValueError:
                pass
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
            _fid, _cat, _icon, title, desc, _tag, key_expr, default_expr, _flag = args
            cat_expr = _cat.strip()
            category = cat_vars.get(cat_expr) or string_literal(cat_expr)
            options.append({
                "prefKey": resolve_key(key_expr, prefs),
                "title": string_literal(title),
                "description": string_literal(desc),
                "isChoice": False,
                "boolDefault": default_expr.strip() == "true",
                "intDefault": 0,
                "choiceValues": [],
                "category": category,
            })
        else:
            if len(args) != 9:
                raise ValueError(f"choice call has {len(args)} args: {body[:160]}")
            _fid, _cat, _icon, title, desc, key_expr, default_expr, labels_expr, values_expr = args
            cat_expr = _cat.strip()
            category = cat_vars.get(cat_expr) or string_literal(cat_expr)
            labels = [java_unescape(m.group(1)) for m in re.finditer(r'"((?:[^"\\]|\\.)*)"', labels_expr)]
            values = [int_literal(tok) for tok in re.findall(r"-?0x[0-9a-fA-F]+|-?\d+", values_expr)]
            if len(labels) != len(values) or not labels:
                raise ValueError(f"choice labels/values mismatch: {labels} {values}")
            options.append({
                "prefKey": resolve_key(key_expr, prefs),
                "title": string_literal(title),
                "description": string_literal(desc),
                "isChoice": True,
                "boolDefault": False,
                "intDefault": int_literal(default_expr),
                "choiceValues": list(zip(labels, values)),
                "category": category,
            })
    return options, counts, cat_titles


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


def java_str(s: str) -> str:
    out = s.replace("\\", "\\\\").replace('"', '\\"').replace("\r", "\\r").replace("\n", "\\n").replace("\t", "\\t")
    return '"' + out + '"'


def build_files():
    prefs = parse_prefs()
    features, counts, cat_titles = parse_feature_registry()
    rules = parse_hider_rules()
    owner_by_key: dict[str, str] = {}
    for owner, constants in OWNER_CONSTANTS.items():
        if owner not in OWNER_VARS:
            raise ValueError(f"Unknown owner patch variable: {owner}")
        for const in constants:
            if const not in prefs:
                raise ValueError(f"Owner constant missing from Prefs: {const}")
            key = prefs[const]
            if key in owner_by_key:
                raise ValueError(f"Key owned twice: {key}")
            owner_by_key[key] = owner
    all_opts = features + rules
    if len(all_opts) != 418:
        raise ValueError(f"Expected 418 feature options (409 baseline + 9 ChapChap extension features incl. panel language), got {len(all_opts)} (counts={counts})")
    seen_keys = set()
    for opt in all_opts:
        key = opt["prefKey"]
        if key in seen_keys:
            raise ValueError(f"Duplicate feature key: {key}")
        seen_keys.add(key)
    bool_keys = [opt["prefKey"] for opt in all_opts if not opt["isChoice"]]
    if len(bool_keys) != 404:
        raise ValueError(f"Expected 404 boolean feature options, got {len(bool_keys)}")

    # ---- feature groups: one consolidated patch per FeatureRegistry category ----
    cat_order = ["messages", "privacy", "feed", "media", "look", "auto", "travel", "developer"]
    cat_patch_names = {
        "messages": "Messages pack",
        "privacy": "Privacy pack",
        "feed": "Feed & UI pack",
        "media": "Media pack",
        "look": "Themes & Look pack",
        "auto": "Auto & Score pack",
        "travel": "Fake Traveler pack",
        "developer": "Developer pack",
    }
    groups = []
    for cat in cat_order:
        members = [o for o in features if o.get("category") == cat]
        if not members:
            raise ValueError(f"Feature category without members: {cat}")
        title, blurb = cat_titles.get(cat, (cat, ""))
        has_default = any(m["isChoice"] or m["boolDefault"] for m in members)
        var = "featureGroup_" + re.sub(r"[^a-zA-Z0-9_]", "_", cat)
        owners = []
        for m in members:
            o = owner_by_key.get(m["prefKey"], "SnapTweaks Menu")
            if o not in owners:
                owners.append(o)
        desc = f"Consolidated {title} options ({len(members)}). {blurb}. Each option sets one feature default; the in-app hub keeps per-feature switches."
        groups.append({
            "kind": "feature",
            "name": cat_patch_names[cat],
            "var": var,
            "default": has_default,
            "description": desc,
            "owners": owners,
            "members": members,
        })

    # ---- hider rule groups: 8 manageable chunks covering all 244 label rules ----
    hider_names = [
        "Hide UI labels \u2014 Chat & profiles",
        "Hide UI labels \u2014 Badges & status",
        "Hide UI labels \u2014 Menus & actions",
        "Hide UI labels \u2014 Filters & discovery",
        "Hide UI labels \u2014 Sharing & groups",
        "Hide UI labels \u2014 Generic controls 1",
        "Hide UI labels \u2014 Generic controls 2",
        "Hide UI labels \u2014 Generic controls 3",
    ]
    hider_sizes = [29, 31, 31, 31, 31, 31, 31, 29]
    if sum(hider_sizes) != len(rules):
        raise ValueError(f"Hider sizes {sum(hider_sizes)} != {len(rules)} rules")
    pos = 0
    for idx, size in enumerate(hider_sizes):
        chunk = rules[pos:pos + size]
        pos += size
        groups.append({
            "kind": "hider",
            "name": hider_names[idx],
            "var": f"hideLabelsGroup_{idx + 1}",
            "default": False,
            "description": f"Consolidated UI label visibility rules ({len(chunk)} options). Turn on only labels this group may hide; options default off.",
            "owners": ["SnapTweaks Menu"],
            "members": chunk,
        })

    lines = [
        "// Auto-generated by tools/generate_patch_options.py from FeatureRegistry.java, HiderRules.java and Prefs.java.",
        "// Do not edit by hand; run `python tools/generate_patch_options.py` and rebuild.",
        "// Features are consolidated into category patches; each feature stays an individual option (and an in-app switch).",
        "package fr.josselinonduty.snapchat",
        "",
        "import app.morphe.patcher.patch.booleanOption",
        "import app.morphe.patcher.patch.patch",
        "import app.morphe.patcher.patch.stringOption",
        "import fr.josselinonduty.snapchat.ads.disableAdsPatch",
        "import fr.josselinonduty.snapchat.core.spoofSignaturePatch",
        "import fr.josselinonduty.snapchat.hollowify.extraFeaturesPatch",
        "import fr.josselinonduty.snapchat.hollowify.fakeSnapScorePatch",
        "import fr.josselinonduty.snapchat.hollowify.hollowifyPortsPatch",
        "import fr.josselinonduty.snapchat.hollowify.plusSpoofPatch",
        "import fr.josselinonduty.snapchat.messages.deletedMessagesPatch",
        "import fr.josselinonduty.snapchat.privacy.privacyControlsPatch",
        "",
        "private fun writeFeatureDefault(prefKey: String, value: String) {",
        "    addManifestMeta(META_PREFIX + \"opt.\" + prefKey, value)",
        "}",
        "",
    ]
    for gi, g in enumerate(groups):
        deps = ["spoofSignaturePatch"] + [OWNER_VARS[o] for o in g["owners"]]
        # dedupe while preserving order
        seen_deps = []
        for d in deps:
            if d not in seen_deps:
                seen_deps.append(d)
        lines += [
            f"val {g['var']} = patch(",
            f"    name = {kt_str(g['name'])},",
            f"    description = {kt_str(g['description'])},",
            f"    default = {'true' if g['default'] else 'false'},",
            ") {",
            "    compatibleWith(SNAPCHAT)",
            "    dependsOn(" + ", ".join(seen_deps) + ")",
        ]
        for oi, m in enumerate(g["members"]):
            var = f"opt{oi}"
            if m["isChoice"]:
                pairs = ", ".join(f"{kt_str(lbl)} to {kt_str(str(val))}" for lbl, val in m["choiceValues"])
                lines += [
                    f"    val {var} by stringOption(",
                    f"        key = {kt_str(m['prefKey'])},",
                    f"        default = {kt_str(str(m['intDefault']))},",
                    f"        values = mapOf({pairs}),",
                    f"        title = {kt_str(m['title'])},",
                    f"        description = {kt_str(m['description'])},",
                    "    )",
                ]
            else:
                lines += [
                    f"    val {var} by booleanOption(",
                    f"        key = {kt_str(m['prefKey'])},",
                    f"        default = {'true' if m['boolDefault'] else 'false'},",
                    f"        title = {kt_str(m['title'])},",
                    f"        description = {kt_str(m['description'])},",
                    "    )",
                ]
        lines += ["    execute {"]
        for oi, m in enumerate(g["members"]):
            var = f"opt{oi}"
            if m["isChoice"]:
                lines.append(f"        writeFeatureDefault({kt_str(m['prefKey'])}, {var} ?: {kt_str(str(m['intDefault']))})")
            else:
                lines.append(f"        writeFeatureDefault({kt_str(m['prefKey'])}, {var}.toString())")
        lines += ["    }", "}", ""]
    patches_text = "\n".join(lines).rstrip() + "\n"

    managed = [
        "// Auto-generated by tools/generate_patch_options.py.",
        "// Boolean registry keys whose effective default comes from a selectable feature option.",
        "package fr.josselinonduty.snapchat;",
        "",
        "import java.util.Arrays;",
        "import java.util.Collections;",
        "import java.util.HashSet;",
        "import java.util.Set;",
        "",
        "public final class PatchManagedPrefs {",
        "    public static final Set<String> BOOL_KEYS = Collections.unmodifiableSet(new HashSet<>(Arrays.asList(",
    ]
    for i, key in enumerate(bool_keys):
        comma = "," if i < len(bool_keys) - 1 else ""
        managed.append(f"            {java_str(key)}{comma}")
    managed += [
        "    )));",
        "",
        "    private PatchManagedPrefs() {}",
        "}",
        "",
    ]
    managed_text = "\n".join(managed)
    specs = [{"var": g["var"], "name": g["name"], "default": g["default"], "options": g["members"]} for g in groups]
    return patches_text, managed_text, specs, bool_keys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if generated files are stale")
    args = ap.parse_args()
    patches_text, managed_text, specs, bool_keys = build_files()
    if args.check:
        stale = []
        if not OUT_PATCHES.exists() or OUT_PATCHES.read_text(encoding="utf-8") != patches_text:
            stale.append(str(OUT_PATCHES.relative_to(ROOT)))
        if not OUT_MANAGED.exists() or OUT_MANAGED.read_text(encoding="utf-8") != managed_text:
            stale.append(str(OUT_MANAGED.relative_to(ROOT)))
        if stale:
            print("Generated files are stale: " + ", ".join(stale) + "; run python tools/generate_patch_options.py")
            sys.exit(1)
        total_opts = sum(len(g["options"]) for g in specs)
        print(f"Generated files are up to date ({len(specs)} consolidated feature patches, {total_opts} options, {len(bool_keys)} managed boolean keys)")
        return
    OUT_PATCHES.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATCHES.write_text(patches_text, encoding="utf-8", newline="\n")
    OUT_MANAGED.write_text(managed_text, encoding="utf-8", newline="\n")
    total_opts = sum(len(g["options"]) for g in specs)
    print(f"Wrote {OUT_PATCHES.relative_to(ROOT)} with {len(specs)} consolidated feature patches ({total_opts} options)")
    print(f"Wrote {OUT_MANAGED.relative_to(ROOT)} with {len(bool_keys)} patch-managed boolean keys")


if __name__ == "__main__":
    main()
