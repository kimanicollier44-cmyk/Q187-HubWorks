#!/usr/bin/env python3
"""Q187-HubWorks — Docker Hub pack guard (Hub ops). Pure stdlib, offline, deterministic."""
import hashlib, json, os, sys
from pathlib import Path

WS = Path(os.environ.get("Q187_WS", Path.home() / "workspace"))

ENGINES = [{'name': 'Quantum187', 'n': 1, 'total': 187, 'planned': 100, 'receipt': 'f777be924a695c2c876abbee6824887a5f81c7c37fdca74337d10be9236fe63e', 'checks_total': None, 'head': '488afe9a', 'docker': 'live'}, {'name': 'Q187x2', 'n': 2, 'total': 374, 'planned': 287, 'receipt': 'da3c658058bc88f77547d9c81225c496a58f36b36daa70905ac46d28f4c3269b', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x3', 'n': 3, 'total': 561, 'planned': 474, 'receipt': '0bb739ee9bd1d3f162fbf864fba819bb641dbf41d0ff5d3e75b519a76bb5b11e', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x4', 'n': 4, 'total': 748, 'planned': 661, 'receipt': '2d0255f0770181507a54209243e638b90fb5f43ca757ab219a910fca9055d00a', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x5', 'n': 5, 'total': 935, 'planned': 848, 'receipt': 'e6127943a9a90e5aec35917173815a1874659b087f6f280f64430d00f946fd39', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x6', 'n': 6, 'total': 1122, 'planned': 1035, 'receipt': 'ad262f36edab3968fc3657a6a61bea3c49d181cfc77fa7f4074dd063c84872de', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x7', 'n': 7, 'total': 1309, 'planned': 1222, 'receipt': '833bb9e4f86cb41e48693ae07ac75e5eac4a0e5e01c6a06ac30e67c6283c149e', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x8', 'n': 8, 'total': 1496, 'planned': 1409, 'receipt': '7e5269ac2467ce0dfee04f02e8ebc8200b538fd4d38c6522cb1b32b012dc0715', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x9', 'n': 9, 'total': 1683, 'planned': 1596, 'receipt': 'a5ca2c0f542c9ef9640d024ed3f6168cdc51de6e259046bd9ac1d531e3db24f7', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x10', 'n': 10, 'total': 1870, 'planned': 1783, 'receipt': '5113243f1796d5b60f7d08a61e136fce4704e86bc130c2312d732be1f568414f', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x11', 'n': 11, 'total': 2057, 'planned': 1970, 'receipt': 'ea2c7392c4af5ccc66d0e7555be1e080f952184616ffd36701d71e5aa95fa14f', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x12', 'n': 12, 'total': 2244, 'planned': 2157, 'receipt': '8cafa58acff3147d3b1c9f2cc5b12f5cc2d6f3c593fff35150401862a98de619', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x13', 'n': 13, 'total': 2431, 'planned': 2344, 'receipt': '66240e6ae798a766f2cb2d07b125f519291cb2140a40b030929d654d64e7b333', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x14', 'n': 14, 'total': 2618, 'planned': 2531, 'receipt': 'd951c09aa84e917be959043e8367f06e4b8e062a965ec26ed4cf60adfe56f76b', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x15', 'n': 15, 'total': 2805, 'planned': 2718, 'receipt': 'c3ab5e66fd895abc6bc26d2d25174dac6c8372432bd2859657ce1ed593e81c41', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x16', 'n': 16, 'total': 2992, 'planned': 2905, 'receipt': 'abbe22ebd3424dd7446105898201a196cb370b7bb3e25cc258c4e2b93b511d0b', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x17', 'n': 17, 'total': 3179, 'planned': 3092, 'receipt': '45433bcc28b3e9b775665687420545cb60974644282c442a70575f986beb7460', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x18', 'n': 18, 'total': 3366, 'planned': 3279, 'receipt': '0c80544b2dd22ed173a90840e6cb1c55bf4ee98dd769f0fa9b9b5dc4ed8337ad', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x19', 'n': 19, 'total': 3553, 'planned': 3466, 'receipt': 'cea4a22bfbde561e7bdba564311b5074622d2bf86b6a40d4cf88194d46708d36', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x20', 'n': 20, 'total': 3740, 'planned': 3653, 'receipt': '104297f5c4ccaaff7e1ab56aaad963c84d68cedd60c4c73c68fed5b70cf78387', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x21', 'n': 21, 'total': 3927, 'planned': 3840, 'receipt': '578cb83b15defa0a459edaea1c62600c41e2204712264ff1fabc21c42e7729c4', 'checks_total': None, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x22', 'n': 22, 'total': 4114, 'planned': 4027, 'receipt': '252b3b9c0bc85420f57d0bf49a4569915b96c08089d6bc01d41fd6883c0362cc', 'checks_total': 8354, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x23', 'n': 23, 'total': 4301, 'planned': 4214, 'receipt': '85c3b79b6ff6977d51c577697aefafa2337f1754d514d99950a467ddbc034768', 'checks_total': 8732, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x24', 'n': 24, 'total': 4488, 'planned': 4401, 'receipt': '558471ff5fee1c6ec13960573b9ab4c3e49ed96633e34e676f8df59d54110a2a', 'checks_total': 9110, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x25', 'n': 25, 'total': 4675, 'planned': 4588, 'receipt': 'dca7d06a1ecf1ba7d41d4e81a45c701f0eab83ede79352dece90e4153b8ad115', 'checks_total': 9488, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x26', 'n': 26, 'total': 4862, 'planned': 4775, 'receipt': '2143ce9fb398520c8d6a7e9d40060deab997e6f6b0eac9177de61b15c611b5f6', 'checks_total': 9866, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x27', 'n': 27, 'total': 5049, 'planned': 4962, 'receipt': '2ebfd4133b55435c4a92a79cb6b7f751672a7b3a43c8f2ec0ca43e90dfcad388', 'checks_total': 10244, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x28', 'n': 28, 'total': 5236, 'planned': 5149, 'receipt': 'd18f70a296f6f085803de0daae17693e823cd778e16a875ba1903caaa61bfb8c', 'checks_total': 10622, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x29', 'n': 29, 'total': 5423, 'planned': 5336, 'receipt': '615232900d0e15cb4bcbb1f2a2945578a78dd9da85830f30bd7e4f3159dbf5fb', 'checks_total': 11000, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x30', 'n': 30, 'total': 5610, 'planned': 5523, 'receipt': '32ee87ee60a79230db02dece0dc091835cae19505c42f4ef4a50abb3a581b08f', 'checks_total': 11378, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x31', 'n': 31, 'total': 5797, 'planned': 5710, 'receipt': 'ed5e2da33e4964a6fe8560d81cfcc1785374210b094bdc6b0356629f84cfc283', 'checks_total': 11756, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x32', 'n': 32, 'total': 5984, 'planned': 5897, 'receipt': 'd624d9145023f3f5db8c748bc46762fd88f43b24ee7921adaed9f88b84d8dcbe', 'checks_total': 12134, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x33', 'n': 33, 'total': 6171, 'planned': 6084, 'receipt': '981911a1eb05e443b35df4e3ed4230600fba8bbd30d59c0181ab3951b58f8c55', 'checks_total': 12512, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x34', 'n': 34, 'total': 6358, 'planned': 6271, 'receipt': 'f3c64611697b46da7cb797f77e7b4fef767e95ea12c19c689d9a3226701a572b', 'checks_total': 12890, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x35', 'n': 35, 'total': 6545, 'planned': 6458, 'receipt': 'a3e8aebd1670291985e3b84da8106c2c806a199be2e2bd64f4fd19a179079895', 'checks_total': 13268, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x36', 'n': 36, 'total': 6732, 'planned': 6645, 'receipt': 'db66eaa2e54d6a142e17eed8a91a590e8fbf6e65c3c2a5d77a0f75edfd69ccb1', 'checks_total': 13646, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x37', 'n': 37, 'total': 6919, 'planned': 6832, 'receipt': 'dd0cbc5d6e33977afde617b704495029ca3901ed132a8a3c004f68297892edd4', 'checks_total': 14024, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x38', 'n': 38, 'total': 7106, 'planned': 7019, 'receipt': '233d8dfb405b9142a8f5d955e61cadb480eb230967cb762bf1d6bc2e324105d2', 'checks_total': 14402, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x39', 'n': 39, 'total': 7293, 'planned': 7206, 'receipt': '74de14cc80aa26267ef5e85811b6ae963d8f0809e1db15852603144870a64693', 'checks_total': 14780, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x40', 'n': 40, 'total': 7480, 'planned': 7393, 'receipt': '9df5636572042ecf832c276e6c3a46534742b0e0910fd970ac518699d9f7630b', 'checks_total': 15158, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x41', 'n': 41, 'total': 7667, 'planned': 7580, 'receipt': 'd47e44bdbbbbc578c8b9d18dc0b0684ba0493df417a84b7cf6a090c54a1dac20', 'checks_total': 15536, 'head': 'unknown', 'docker': 'live'}, {'name': 'Q187x42', 'n': 42, 'total': 7854, 'planned': 7767, 'receipt': '50952898638f83e5da180e213599cfeda03b2767305bb05ec3cd478f54a992bc', 'checks_total': 15914, 'head': '8062d18f', 'docker': 'not published'}, {'name': 'Q187x43', 'n': 43, 'total': 8041, 'planned': 7954, 'receipt': '2345ed2dd9f507d04220d3025863c37c33e9a9f9a318eeeba88579a2f0520b05', 'checks_total': 16292, 'head': '9b9b7a30', 'docker': 'not published'}, {'name': 'Q187x44', 'n': 44, 'total': 8228, 'planned': 8141, 'receipt': '4b596abce31c35fc429b83581962f5b070c463d3eb67102df4e91bf9f92d8443', 'checks_total': 16670, 'head': '23d91f45', 'docker': 'not published'}, {'name': 'Q187x45', 'n': 45, 'total': 8415, 'planned': 8328, 'receipt': '8a0ec4be00add350341ec6066c3009da9f4bca81d8c3c9ec4b78557e43b5a21a', 'checks_total': 17048, 'head': '997e0cce', 'docker': 'not published'}, {'name': 'Q187x46', 'n': 46, 'total': 8602, 'planned': 8515, 'receipt': 'b292c7a0dd6d93ef6326b228a8890fb991ca975d09d89f19911535daeab21393', 'checks_total': 17426, 'head': 'a1cc695a', 'docker': 'not published'}, {'name': 'Q187x47', 'n': 47, 'total': 8789, 'planned': 8702, 'receipt': '03d4c76f0d826c73a81664cba10146dcec7c16c7ab571273a117661e1eb67f6a', 'checks_total': 17804, 'head': '5681890e', 'docker': 'not published'}, {'name': 'Q187x48', 'n': 48, 'total': 8976, 'planned': 8889, 'receipt': '0ce99ce67c9ff7219d05ff128f29582076758a5a69948a6f74249dafb4ef518f', 'checks_total': 18182, 'head': '125a733e', 'docker': 'not published'}, {'name': 'Q187x49', 'n': 49, 'total': 9163, 'planned': 9076, 'receipt': '1b084f1d603edd8a5124ac411423ece57fc0d2d3fd962f9c1e53e971d56014ae', 'checks_total': 18560, 'head': '76c9b4fe', 'docker': 'not published'}, {'name': 'Q187x50', 'n': 50, 'total': 9350, 'planned': 9263, 'receipt': '5a3333340b509a672005eabe02a6606de04c25f7585d291aca9a0b645e1a6c4b', 'checks_total': 18938, 'head': '23107eaf', 'docker': 'not published'}, {'name': 'Q187x51', 'n': 51, 'total': 9537, 'planned': 9450, 'receipt': 'e2efad6b333f3bc60fc88713d2c27e4d30d40b43538f60732294a9072c14b295', 'checks_total': 19316, 'head': '63ec5c82', 'docker': 'not published'}, {'name': 'Repo-DivisionX', 'n': 52, 'total': 9537, 'planned': 9450, 'receipt': '4bfef6f42396cd00f66dbf2a0e9f36aa9795a8f996c3380af1948ef1b921df71', 'checks_total': 19152, 'head': '245b4e1d', 'docker': 'live'}]
BY_NAME = {e["name"]: e for e in ENGINES}
OVERVIEW_LIMIT = 25_000
CATEGORIES = ["Machine learning & AI", "Developer tools", "Security"]

def make_short(e):
    h = (f"{e['name']}: {e['total']} quantum divisions—87 repos merged + "
         f"{e['planned']} new to build, SIx + Argon 4 DECIDER")
    heads = [h, h.replace(" quantum divisions", " divisions"),
             h.replace(" new to build", " to build"),
             h.replace(" quantum divisions", " divisions").replace(" new to build", " to build")]
    tail = ", offline."
    clauses = [", HOLD-gated", ", hash-chained", ", zero-network", ", O(1) routing",
               ", stdlib-only", ", deterministic", ", fleet-verified", ", receipt-true",
               ", offline-first", ", cap-aware", ", audit-ready", ", fully local",
               ", local", ", pure", ", true", ", ops"]
    for head in heads:
        gap = 100 - len(head) - len(tail)
        if gap < 0:
            continue
        dp = {0: []}
        for c in clauses:
            for s, used in list(dp.items()):
                ns = s + len(c)
                if ns <= gap and ns not in dp:
                    dp[ns] = used + [c]
        if gap in dp:
            return head + "".join(dp[gap]) + tail
    raise ValueError(f"cannot build 100-char short for {e['name']}")

def make_overview(e):
    text = f"""# {e['name']}

**{e['total']} divisions. One engine. 87 quantum repos merged + {e['planned']} more to create.**

{e['name']} by Darion Kellar is part of the Q187 family: a pure Python 3.12
standard-library engine, offline and deterministic, routing every division
O(1) by id, name, or codename.

## Pull and run

```bash
docker pull credkellar/{e['name'].lower()}:latest
docker run --rm credkellar/{e['name'].lower()} python main.py checks
docker run --rm credkellar/{e['name'].lower()} python main.py divisions
```

## Verified

- divisions: {e['total']} (87 merged + {e['planned']} planned)
- cycle receipt sha256: `{e['receipt']}`
- checks: {e['checks_total'] if e['checks_total'] else 'see engine checks mode'}

## Honest scope

Offline registry and models only. The {e['planned']} planned divisions are
repos TO CREATE, labelled planned everywhere, not claimed to exist yet.
"""
    guard_overview(text)
    return text

def guard_overview(text):
    if len(text) > OVERVIEW_LIMIT:
        raise ValueError(f"overview {len(text)} chars exceeds Hub limit {OVERVIEW_LIMIT}")
    return True

def run_checks():
    items = []
    sample = [BY_NAME[n] for n in ("Quantum187", "Q187x43", "Q187x51", "Repo-DivisionX")]
    items.append(("short is exactly 100 chars for samples",
                  all(len(make_short(e)) == 100 for e in sample)))
    items.append(("short is exactly 100 chars for all 52 engines",
                  all(len(make_short(e)) == 100 for e in ENGINES)))
    items.append(("overview under the 25000-char guard for all engines",
                  all(len(make_overview(e)) <= OVERVIEW_LIMIT for e in ENGINES)))
    try:
        guard_overview("x" * (OVERVIEW_LIMIT + 1)); guard_ok = False
    except ValueError:
        guard_ok = True
    items.append(("guard rejects an oversized overview", guard_ok))
    items.append(("categories are the family three", CATEGORIES ==
                  ["Machine learning & AI", "Developer tools", "Security"]))
    items.append(("52 engines seeded", len(ENGINES) == 52))
    return items

def main(argv):
    mode = argv[1] if len(argv) > 1 else "checks"
    if mode == "checks":
        items = run_checks()
        ok = sum(1 for _, v in items if v)
        for label, v in items:
            print(("PASS " if v else "FAIL ") + label)
        print(f"CHECKS {ok}/{len(items)}")
        return 0 if ok == len(items) else 1
    if mode == "pack":
        e = BY_NAME[argv[2]]
        out = Path("hubpack") / e["name"]
        out.mkdir(parents=True, exist_ok=True)
        (out / "short-description.txt").write_text(make_short(e) + "\n")
        (out / "categories.txt").write_text("\n".join(CATEGORIES) + "\n")
        (out / "overview.md").write_text(make_overview(e))
        print(f"pack -> {out} (short 100 chars, overview {len(make_overview(e))} chars)")
        return 0
    if mode == "verify":
        name = argv[2]
        slug = name.lower().replace("repo-divisionx", "repo-divisionx")
        pack = WS / "your_files" / f"{slug}-dockerhub"
        ov = pack / "overview.md"
        if not ov.exists():
            print(f"no existing pack at {pack}")
            return 1
        text = ov.read_text()
        short = (pack / "short-description.txt").read_text().strip()
        print(f"overview chars: {len(text)} (limit {OVERVIEW_LIMIT}) fits: {len(text) <= OVERVIEW_LIMIT}")
        print(f"short chars: {len(short)} (must be 100) ok: {len(short) == 100}")
        return 0 if len(text) <= OVERVIEW_LIMIT and len(short) == 100 else 1
    if mode == "limits":
        print(f"short description: exactly 100 chars")
        print(f"overview: at most {OVERVIEW_LIMIT} chars (hard guard)")
        print(f"categories: exactly 3 — {', '.join(CATEGORIES)}")
        return 0
    print(__doc__)
    return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
