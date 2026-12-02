"""Point menuData.ts at enhanced menu images."""
from __future__ import annotations

import re
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "src" / "data" / "menuData.ts"
text = path.read_text(encoding="utf-8")

new_imports = """/* Menu images — enhanced close-up / cinematic grades for luxury presentation */
import img_soondubu_jjigae_0_jpg from '../assets/menu/enhanced/soondubu-jjigae.jpg';
import img_bibimbap_1_jpg from '../assets/menu/enhanced/bibimbap.jpg';
import img_bulgogi_2_jpg from '../assets/menu/enhanced/bulgogi.jpg';
import img_la_galbi_3_jpg from '../assets/menu/enhanced/la-galbi.jpg';
import img_pork_belly_slices_4_jpg from '../assets/menu/enhanced/pork-belly.jpg';
import img_duk_mandu_guk_5_jpg from '../assets/menu/enhanced/duk-mandu-guk.jpg';
import img_dukbokki_6_jpg from '../assets/menu/enhanced/dukbokki.jpg';
import img_la_galbi_and_bibim_naengmyun_7_jpg from '../assets/menu/enhanced/la-galbi-bibim-naengmyun.jpg';
import img_kimch_jaeyook_bokum_8_jpg from '../assets/menu/enhanced/kimch-jaeyook-bokum.jpg';
import img_ojinhgo_bokum_9_jpg from '../assets/menu/enhanced/ojinhgo-bokum.jpg';
import img_saba_gui_10_jpg from '../assets/menu/enhanced/saba-gui.jpg';
import img_japchae_11_jpg from '../assets/menu/enhanced/japchae.jpg';
import img_haemul_pajun_12_jpg from '../assets/menu/enhanced/haemul-pajun.jpg';
import img_mandu_13_jpg from '../assets/menu/enhanced/mandu.jpg';
import img_edamame_14_jpg from '../assets/menu/enhanced/edamame.jpg';
import img_kimchi_jjigae_15_jpg from '../assets/menu/enhanced/kimchi-jjigae.jpg';
import img_galbisal_gukbap_16_jpg from '../assets/menu/enhanced/galbisal-gukbap.jpg';
import img_gae_jang_17_jpg from '../assets/menu/enhanced/gae-jang.jpg';
import img_hwe_deopbap_18_jpg from '../assets/menu/enhanced/hwe-deopbap.jpg';
import img_yuk_hwe_bibimbap_19_jpg from '../assets/menu/enhanced/yuk-hwe-bibimbap.jpg';
import img_jang_o_gui_20_jpg from '../assets/menu/enhanced/jang-o-gui.jpg';
import img_combo_bulgogi_and_dak_gui_21_jpg from '../assets/menu/enhanced/combo-bulgogi-dak-gui.jpg';
import img_spicy_baby_back_ribs_22_jpg from '../assets/menu/enhanced/spicy-baby-back-ribs.jpg';
import img_chicken_teriyaki_23_jpg from '../assets/menu/enhanced/chicken-teriyaki.jpg';
import img_dak_gui_24_jpg from '../assets/menu/enhanced/dak-gui.jpg';
import img_california_roll_25_jpg from '../assets/menu/enhanced/california-roll.jpg';
import img_shrimp_tempura_roll_26_jpg from '../assets/menu/enhanced/shrimp-tempura-roll.jpg';
import img_firecracker_roll_27_jpg from '../assets/menu/enhanced/firecracker-roll.jpg';
import img_crispy_california_roll_28_jpg from '../assets/menu/enhanced/crispy-california-roll.jpg';
import img_oakey_dokey_roll_29_jpg from '../assets/menu/enhanced/oakey-dokey-roll.jpg';
import img_salmon_avocado_roll_30_jpg from '../assets/menu/enhanced/salmon-avocado-roll.jpg';
import img_udon_31_jpg from '../assets/menu/enhanced/udon.jpg';
import img_bibim_guksu_32_jpg from '../assets/menu/enhanced/bibim-guksu.jpg';
import img_saeng_galbi_jpg from '../assets/menu/enhanced/saeng-galbi.jpg';
import img_yookhwe_jpg from '../assets/menu/enhanced/yookhwe.jpg';
import img_hanjeongsik_dinner_b_jpg from '../assets/menu/enhanced/hanjeongsik-dinner-b.jpg';
"""

text2, n = re.subn(
    r"(?s)/\*.*?from '\.\./assets/menu/ubereats/bibim-guksu-32\.jpg';\n",
    new_imports,
    text,
    count=1,
)
if n != 1:
    # Already rewritten or different path
    if "assets/menu/enhanced/" in text:
        text2 = text
        print("imports already enhanced; updating missing image wires only")
    else:
        raise SystemExit(f"import replace failed (n={n})")

replacements = [
    ('id: "ue-yookhwe-26",', "image: undefined,", "image: img_yookhwe_jpg,"),
    ('id: "ue-bulgogi-jungsik-32",', "image: undefined,", "image: img_hanjeongsik_dinner_b_jpg,"),
    ('id: "ue-saeng-galbi-40",', "image: undefined,", "image: img_saeng_galbi_jpg,"),
]

for id_marker, old, new in replacements:
    idx = text2.find(id_marker)
    if idx < 0:
        print("missing id", id_marker)
        continue
    end = idx + 550
    chunk = text2[idx:end]
    if old not in chunk:
        if new in chunk:
            print("already wired", id_marker)
        else:
            print("no undefined near", id_marker)
        continue
    text2 = text2[:idx] + chunk.replace(old, new, 1) + text2[end:]
    print("updated", id_marker)

path.write_text(text2, encoding="utf-8")
print("menuData updated")
